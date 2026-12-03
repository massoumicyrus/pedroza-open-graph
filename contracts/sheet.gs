// Contracts runner for Google Sheets. Paste into Extensions > Apps Script, save, reload the sheet.
// Column A of a row = one call {"method","url","headers","body"}. Column C = its number.
// "Run selected row" sends it and writes the reply into column B. Nothing runs by itself.
// {{KEY}}        = the owner key from Contracts > Set owner key (stored in your user properties, never in a cell)
// {{row:N.path}} = a value from the reply of call N (read from column B of the row whose column C is N)
// {{sha2:ID}}    = the first 2 hex characters of sha256(ID)

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Contracts')
    .addItem('Run selected row', 'runSelectedRows')
    .addItem('Run every no-key row (levels 1-4)', 'runReadRows')
    .addItem('Set owner key', 'setOwnerKey')
    .addItem('Forget owner key', 'forgetOwnerKey')
    .addToUi();
}

function setOwnerKey() {
  var ui = SpreadsheetApp.getUi();
  var a = ui.prompt('Owner key', 'Needed only for levels 5-6 (writes). Stored in your Google user properties, not in the sheet.', ui.ButtonSet.OK_CANCEL);
  if (a.getSelectedButton() === ui.Button.OK) PropertiesService.getUserProperties().setProperty('MISC_KEY', a.getResponseText().trim());
}

function forgetOwnerKey() { PropertiesService.getUserProperties().deleteProperty('MISC_KEY'); }

function runSelectedRows() {
  var sheet = SpreadsheetApp.getActiveSheet(), range = sheet.getActiveRange();
  for (var r = range.getRow(); r < range.getRow() + range.getNumRows(); r++) runRow(sheet, r);
}

function runReadRows() {
  var sheet = SpreadsheetApp.getActiveSheet(), last = sheet.getLastRow();
  var levels = sheet.getRange(1, 4, last, 1).getValues();
  for (var r = 1; r <= last; r++) if (/^LEVEL [1-4]$/.test(String(levels[r - 1][0]))) runRow(sheet, r);
}

function runRow(sheet, row) {
  var a = String(sheet.getRange(row, 1).getValue()).trim();
  if (a.charAt(0) !== '{') return;
  var call;
  try { call = JSON.parse(a); } catch (e) { sheet.getRange(row, 2).setValue('Column A is not valid JSON: ' + e.message); return; }
  if (!call.method || !call.url) return;
  var key = PropertiesService.getUserProperties().getProperty('MISC_KEY') || '';
  var url = fill(call.url, sheet, key), headers = fill(call.headers || {}, sheet, key), body = fill(call.body, sheet, key);
  if (JSON.stringify(headers).indexOf('{{KEY}}') >= 0 || (key === '' && JSON.stringify(call.headers || {}).indexOf('{{KEY}}') >= 0)) {
    sheet.getRange(row, 2).setValue('This call needs the owner key: Contracts > Set owner key.'); return;
  }
  var opts = { method: call.method.toLowerCase(), headers: {}, muteHttpExceptions: true, followRedirects: false };
  for (var h in headers) {
    if (h.toLowerCase() === 'content-type') opts.contentType = headers[h]; else opts.headers[h] = headers[h];
  }
  if (body !== null && body !== undefined) opts.payload = JSON.stringify(body);
  var t0 = Date.now(), res = UrlFetchApp.fetch(url, opts), ms = Date.now() - t0;
  var text = res.getContentText(), status = res.getResponseCode();
  try { text = JSON.stringify(JSON.parse(text), null, 1); } catch (e) {}
  storeFull(sheet, row, text);
  var shown = text.length > 45000 ? text.slice(0, 45000) + '\n… (' + (text.length - 45000) + ' more characters: the whole reply is in tab _replies)' : text;
  sheet.getRange(row, 2).setNumberFormat('@').setValue('HTTP ' + status + ' · ' + ms + ' ms · ' + new Date().toISOString() + ' · ' + text.length + ' characters\n\n' + shown);
  SpreadsheetApp.flush();
}

function fill(x, sheet, key) {
  if (x === null || x === undefined) return x;
  if (Array.isArray(x)) return x.map(function (v) { return fill(v, sheet, key); });
  if (typeof x === 'object') { var o = {}; for (var k in x) o[k] = fill(x[k], sheet, key); return o; }
  if (typeof x !== 'string') return x;
  var whole = x.match(/^\{\{([^}]+)\}\}$/);
  if (whole) return value(whole[1], sheet, key);
  return x.replace(/\{\{([^}]+)\}\}/g, function (_, t) { var v = value(t, sheet, key); return typeof v === 'string' ? v : JSON.stringify(v); });
}

function value(tok, sheet, key) {
  if (tok === 'KEY') return key || '{{KEY}}';
  if (tok.indexOf('sha2:') === 0) {
    var d = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, tok.slice(5), Utilities.Charset.UTF_8);
    return ((d[0] + 256) % 256).toString(16).replace(/^(.)$/, '0$1');
  }
  var m = tok.match(/^row:(\d+)\.([^|]+)(\|url)?$/);
  if (!m) throw new Error('Unknown placeholder {{' + tok + '}}');
  var nums = sheet.getRange(1, 3, sheet.getLastRow(), 1).getValues(), r = -1;
  for (var i = 0; i < nums.length; i++) if (String(nums[i][0]) === m[1]) { r = i + 1; break; }
  if (r < 0) throw new Error('No row with number ' + m[1] + ' in column C');
  var b = String(sheet.getRange(r, 2).getValue()), cut = b.indexOf('\n\n'), txt = b.slice(cut + 2);
  if (/\n… \(\d+ more characters[^\n]*$/.test(txt)) {
    txt = readFull(sheet, r);
    if (txt === null) { runRow(sheet, r); txt = readFull(sheet, r); }
  }
  var v = JSON.parse(txt);
  m[2].split('.').forEach(function (p) { v = Array.isArray(v) ? v[Number(p)] : v[p]; });
  return m[3] ? encodeURIComponent(v) : v;
}

// Replies longer than one cell are kept whole in tab _replies: column A = "<tab>!<row>", B.. = 45,000-character parts.
function repliesTab() {
  var book = SpreadsheetApp.getActiveSpreadsheet();
  return book.getSheetByName('_replies') || book.insertSheet('_replies');
}
function storeFull(sheet, row, text) {
  var t = repliesTab(), id = sheet.getName() + '!' + row, last = t.getLastRow(), at = last + 1;
  if (last) { var ids = t.getRange(1, 1, last, 1).getValues(); for (var i = 0; i < ids.length; i++) if (ids[i][0] === id) { at = i + 1; t.getRange(at, 1, 1, t.getMaxColumns()).clearContent(); break; } }
  var parts = [id]; for (var k = 0; k < text.length; k += 45000) parts.push(text.slice(k, k + 45000));
  if (parts.length > t.getMaxColumns()) t.insertColumnsAfter(t.getMaxColumns(), parts.length - t.getMaxColumns());
  t.getRange(at, 1, 1, parts.length).setNumberFormat('@').setValues([parts]);
}
function readFull(sheet, row) {
  var t = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('_replies');
  if (!t || !t.getLastRow()) return null;
  var id = sheet.getName() + '!' + row, vals = t.getRange(1, 1, t.getLastRow(), t.getMaxColumns()).getValues();
  for (var i = 0; i < vals.length; i++) if (vals[i][0] === id) return vals[i].slice(1).join('');
  return null;
}
