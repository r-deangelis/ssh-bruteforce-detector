def count_failed_by_ip(path):
    counts = {}
    with open(path) as f:
        for line in f:
            if "Failed password" in line:
                parts = line.split()
                i = parts.index("from")
                ip = parts[i + 1]
                counts[ip] = counts.get(ip, 0) + 1
    return counts    

def find_suspicious(counts, threshold=5):
    suspicious = []
    for ip in counts:
        if counts[ip] >= threshold:
            suspicious.append(ip)
    return suspicious

counts = count_failed_by_ip("sample_auth.log")
print(find_suspicious(counts))
