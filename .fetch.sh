#!/bin/zsh
id=$1; f=parts/$id.json
[ -s $f ] && exit 0
for t in 1 2 3 4 5; do
  c=$(curl -s -m 300 -H "x-sheets-key: $(cat ~/.misc-sheets-key)" "https://miscsubjects.com/api/r2/objects?key=state/graphs/pedroza/parts/$id.json" -o $f.tmp -w "%{http_code}")
  if [ "$c" = 200 ]; then mv $f.tmp $f; exit 0; fi; sleep $((t*3))
done; echo "FAIL $id $c" >> fail.log
