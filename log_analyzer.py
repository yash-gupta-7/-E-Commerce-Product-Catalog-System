import re
from collections import Counter, defaultdict

# Simulated Server Log using Python's standard logging format:
# %(asctime)s - %(name)s - %(levelname)s - %(message)s
# Example format: "2023-10-27 14:32:01,123 - payment_gateway - ERROR - Connection timeout"
simulated_logs = [
    "2023-10-27 10:15:30,452 - auth_service - INFO - User logged in successfully",
    "2023-10-27 10:15:32,100 - auth_service - WARNING - Invalid password attempt",
    "2023-10-27 10:16:05,888 - db_connection - ERROR - Connection lost to database",
    "2023-10-27 10:16:10,023 - db_connection - CRITICAL - Database failed to restart",
    "2023-10-27 10:17:45,111 - payment_gateway - INFO - Payment processed for order 123",
    "2023-10-27 10:18:00,555 - payment_gateway - ERROR - Payment declined by bank",
    "2023-10-27 10:18:15,302 - auth_service - INFO - User logged out",
    "2023-10-27 10:19:20,777 - db_connection - ERROR - Connection lost to database",
    "2023-10-27 10:19:55,444 - payment_gateway - WARNING - High latency detected",
    "2023-10-27 10:20:10,123 - email_service - INFO - Welcome email sent to user",
    "2023-10-27 10:21:05,999 - email_service - ERROR - SMTP server not responding",
    "2023-10-27 10:22:30,222 - auth_service - WARNING - Invalid password attempt",
    "2023-10-27 10:23:45,888 - db_connection - ERROR - Connection lost to database",
    "2023-10-27 10:25:00,100 - auth_service - ERROR - Rate limit exceeded",
    "2023-10-27 10:26:15,555 - db_connection - INFO - Connection restored"
]

def parse_logs(log_lines):
    """
    Parses a list of log strings into a list of dictionaries.
    Uses regex to extract timestamp, module (name), level, and message.
    """
    parsed_logs = []
    # Regex pattern to match standard logging format: 
    # YYYY-MM-DD HH:MM:SS,ms - module - LEVEL - message
    pattern = re.compile(r'^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3}) - (?P<module>\w+) - (?P<level>[A-Z]+) - (?P<message>.*)$')
    
    for line in log_lines:
        match = pattern.match(line)
        if match:
            parsed_logs.append(match.groupdict())
            
    return parsed_logs

def analyze_logs(logs):
    """
    Analyzes parsed log dictionaries using Counter and defaultdict.
    Returns a summary dictionary.
    """
    # Counters for different metrics
    level_counts = Counter()
    module_counts = Counter()
    error_message_counts = Counter()
    
    # Group errors by module
    errors_by_module = defaultdict(list)
    
    total_entries = len(logs)
    error_count = 0
    
    for log in logs:
        level = log['level']
        module = log['module']
        message = log['message']
        
        # Track levels and active modules
        level_counts[level] += 1
        module_counts[module] += 1
        
        # Process specifically ERROR and CRITICAL
        if level in ('ERROR', 'CRITICAL'):
            error_count += 1
            error_message_counts[message] += 1
            errors_by_module[module].append(message)
            
    # Calculate error rate as a percentage rounded to 2 decimal places
    error_rate = round((error_count / total_entries * 100), 2) if total_entries > 0 else 0
    
    # Retrieve top metrics securely
    busiest_module = module_counts.most_common(1)[0][0] if module_counts else None
    
    # Most common error messages formatted as a list of tuples: [(message, count), ...]
    top_errors = error_message_counts.most_common(3)
    
    summary = {
        'total_entries': total_entries,
        'error_rate': f"{error_rate}%",
        'top_errors': top_errors,
        'busiest_module': busiest_module,
        'level_distribution': dict(level_counts),
        'errors_by_module': dict(errors_by_module)
    }
    
    return summary

if __name__ == "__main__":
    import pprint
    
    print("--- 1. Parsing Simulated Logs ---")
    parsed = parse_logs(simulated_logs)
    print(f"Successfully parsed {len(parsed)} log entries.\n")
    
    print("--- 2. Log Analysis Summary ---")
    summary = analyze_logs(parsed)
    pprint.pprint(summary)
    
    print("\n--- 3. Detailed Errors Grouped by Module ---")
    for module, errors in summary['errors_by_module'].items():
        print(f"[{module.upper()}] has {len(errors)} error(s):")
        for err in set(errors):  # Using set to show unique errors per module easily here
            count = errors.count(err)
            print(f"  - {err} (x{count})")

    print("\n--- SELF-STUDY: Python Logging Module ---")
    print("1. Format String (%(...)s):")
    print("   The logging module uses LogRecord attributes for formatting strings.")
    print("   Common fields are %(asctime)s (time), %(name)s (logger name/module),")
    print("   %(levelname)s (INFO/ERROR), and %(message)s (the actual logged text).")
    print("\n2. Adding this to a Real Application:")
    print("   import logging")
    print("   logging.basicConfig(")
    print("       filename='app.log',")
    print("       level=logging.INFO,")
    print("       format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'")
    print("   )")
    print("   logger = logging.getLogger('auth_service')")
    print("   logger.error('Invalid password attempt')")
