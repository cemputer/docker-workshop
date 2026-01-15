import sys
import pandas as pd
import pyarrow

def main():
    if len(sys.argv)<2:
        print("Error: missing input file argument")
        return
    
    input_file = sys.argv[1]
    output_file="output.parquet"

    print(f"Processing {input_file}")

    #Read data
    df = pd.read_csv(input_file)
    print("Data shape:", df.shape)

    df.to_parquet(output_file, engine='pyarrow')
    print("Success. {output_file} was created.")

if __name__ == '__main__':#Bu kontrol, "Sadece ben doğrudan çağırılırsam çalış, import edilirsem bekle" demektir.
    main()