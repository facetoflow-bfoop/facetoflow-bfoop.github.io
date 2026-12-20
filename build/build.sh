set -e
cd /home/claude/app; python3 conv.py > /tmp/conv.txt; head -1 /tmp/conv.txt
python3 bundle.py; python3 sums.py; python3 patch.py >/dev/null; python3 meta.py
