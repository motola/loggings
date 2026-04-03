import argparse

def parser_data_array(log_file):   
    with open(log_file) as f:
        return f.readlines()

def count_log_levels(log_file):
    dict_levels = {"INFO": 0, "WARNING": 0, "ERROR": 0, "DEBUG": 0, "CRITICAL": 0}
    parsed_data = parser_data_array(log_file)
    for error_logs in parsed_data:
        error_logs = error_logs.strip()
        print(error_logs)
        if "ERROR" in error_logs:
            dict_levels["ERROR"] += 1
        elif "INFO" in error_logs:
            dict_levels["INFO"] += 1
        elif "WARNING" in error_logs:
            dict_levels["WARNING"] += 1
        elif "DEBUG" in error_logs:
            dict_levels["DEBUG"] += 1
        elif "CRITICAL" in error_logs:
            dict_levels["CRITICAL"] += 1
    return dict_levels
            

def log_output(log_file):
    file_count = count_log_levels(log_file)

    log_results = f"""
    Output:

    Level                    Count
    _ _ _ _ _ _              _ _ _ _ _ _
    INFO                     {file_count["INFO"]}
    WARNING                  {file_count["WARNING"]}
    ERROR                    {file_count["ERROR"]}
    DEBUG                    {file_count["DEBUG"]}
    CRITICAL                 {file_count["CRITICAL"]}
    """

    return log_results
    


argparser = argparse.ArgumentParser()
argparser.add_argument("log_file")
args = argparser.parse_args()
result = log_output(args.log_file)
result2 = log_output(args.log_file)
print(f"result: {result}")
print(f"result2: {result2}")
