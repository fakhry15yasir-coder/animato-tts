cd /tmp/claude-0/s/032620650438/scratchpad/film; export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1; H=../hf/node_modules/.bin/hyperframes
$H render --help | grep -iE "^ *(-|--).{0,90}" | cut -c1-120 | head -40
$H render --output ../final.mp4 --fps 30 --crf 15 2>&1 | tail -15; echo ALLDONE
