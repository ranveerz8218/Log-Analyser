def main():
    def read_logs(filename):
        try:
            with open (filename,"r") as file:
                logs = file.readlines()
                return logs
        except FileNotFoundError:
            print("File doesn't exist")
            return None

    def analyse_logs(logs):
        info=0
        error=0
        warning=0
        unknown=0
        total=len(logs)
        if total==0:
            return(0,0,0,0,0,0,0,0,0)
        
        for line in logs:
            if "INFO:" in line:
                info+=1
            elif "ERROR:" in line:
                error+=1
            elif "WARNING:" in line:
                warning+=1
            else:
                unknown+=1

        infopercentage=(info/total)*100
        errorpercentage=(error/total)*100
        warningpercentage=(warning/total)*100
        unknownpercentage=(unknown/total)*100
        return(total,info,error,warning,unknown,infopercentage,errorpercentage,warningpercentage,unknownpercentage)

    def displayreport(result):
        total,info,error,warning,unknown,ip,ep,wp,up=result
        print("\nLog Analysis Report")
        print("TOTAL:",total)
        print(f"INFO:{info} ({ip:.1f}%)")
        print(f"ERROR:{error}({ep:.1f}%)")
        print(f"WARNING:{warning}({wp:.1f}%)")
        print(f"UNKNOWN:{unknown}({up:.1f}%)")