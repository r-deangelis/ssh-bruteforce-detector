import sys

USAGE = "Usage: python3 detector.py LOGFILE [THRESHOLD]"

if len(sys.argv) < 2:
    print(USAGE, file=sys.stderr)
    sys.exit(2)
def count_failed_by_ip(path):
    counts = {}
    try:
        with open(path) as f:
            for line in f:
                if "Failed password" in line:
                    parts = line.split()
                    i = parts.index("from")
                    ip = parts[i + 1]
                    counts[ip] = counts.get(ip, 0) + 1
    except FileNotFoundError:
        print(f"Error: file not found: {path}", file=sys.stderr)
        sys.exit(1)
    return counts    

def find_suspicious(counts, threshold):
    suspicious = []
    for ip in counts:
        if counts[ip] >= threshold:
            suspicious.append(ip)
    return suspicious

counts = count_failed_by_ip(sys.argv[1])
if len(sys.argv) == 3:
    print(find_suspicious(counts, int(sys.argv[2])))
else:
    print(find_suspicious(counts, 5))
