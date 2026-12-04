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

print(count_failed_by_ip("sample_auth.log"))
