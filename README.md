# Detector of brute-force attacks in SSH log files

My tool reads an SSH log file line by line and checks the lines that contain "Failed password".
It counts these lines for each source IP address and stores the result in a dictionary.
Finally, it prints the IP addresses that reach the threshold (5 failed login attempts by default).

## Usage

```
python3 detector.py <log_file> [threshold]
```

- `log_file`: path to an SSH auth log (for example `/var/log/auth.log`)
- `threshold`: optional; number of failed logins per IP that triggers an alert (default: 5)

Example with the sample log in this repository:

```
$ python3 detector.py sample_auth.log
['203.0.113.45']
```

The sample log uses documentation IP addresses (RFC 5737).
