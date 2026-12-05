# Detector of brute-force attacks in SSH log files

My tool reads an SSH log file line by line and checks the lines that contain "Failed password".
It counts these lines for each source IP address and stores the result in a dictionary.
Finally, it prints the IP addresses with 5 or more failed login attempts: if the count is 5 or more, it is probably a brute-force attack.

## Usage

```bash
python3 detector.py
```

The default threshold is 5. You can change it in `find_suspicious(counts, threshold)`.
