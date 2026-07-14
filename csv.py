import pandas as pd
from pathlib import Path

class csv_analyzer:
    def path_query(self):
        folder_path=input("Enter the path of the folder:")
        return folder_path
    def csv_reader(self,path):
        dfs=[]
        folder=Path(path)
        for file_processed,file in enumerate(folder.rglob("*.csv"),start=1):
            df=pd.read_csv(file)
            dfs.append(df)
        if not dfs:
            return 0,False
        final_df=pd.concat(dfs,ignore_index=True)
        return file_processed,final_df
    def clean_csv(self,dataframe):
        filtered_dataframe=dataframe.drop_duplicates(subset="Invoice No")
        return filtered_dataframe
    def create_file(self,dataframe,folder_path):
        file=Path(folder_path) / "Weekly_report.csv"
        dataframe.to_csv(file,index=False)
    def statistics(self,files,dataframe,unfiltered_df):
        dataframe["Sales"]=dataframe['Quantity']*dataframe["Price"]
        product_group=dataframe.groupby("Product")["Quantity"].sum()
        removed_invoices=len(unfiltered_df)-len(dataframe)
        print(f"Weekly Summary\n{'-'*22}\nFiles Processed:{files}\nInvoices:{len(dataframe)}\nRevenue:${dataframe['Sales'].sum()}\nBest Product:{product_group.idxmax()}\nRemoved Duplicates:{removed_invoices}")
    def main(self):
        path=self.path_query()
        index,raw_dataframe=self.csv_reader(path)
        if not raw_dataframe:
            return
        filtered_dataframe=self.clean_csv(raw_dataframe)
        self.create_file(filtered_dataframe,path)
        self.statistics(index,filtered_dataframe,raw_dataframe)

csv_analyzer().main()