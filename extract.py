from office365.runtime.auth.user_credential import UserCredential
from office365.sharepoint.client_context import ClientContext
import configparser
import pandas as pd

def extract():
    config=configparser.ConfigParser()
    config.read('src/config.ini')

    site_url=config['SharePoint']['site_url']
    folder_url=config['SharePoint']['folder_url']
    username=config['SharePoint']['username']
    password=config['SharePoint']['password']
    ctx=ClientContext(site_url).with_credentials(UserCredential(username,password))
    folder=ctx.web.get_folder_by_server_relative_url(folder_url)
    files=folder.files
    ctx.load(files)
    ctx.execute_query()

    for file in files:
        file_name=file.properties["Name"]
        if file_name.endswith('.json'):
            file=ctx.web.get_file_by_server_relative_url(folder_url+'/'+'sales_transactions_nested.json')
            ctx.load(file)
            ctx.execute_query()
        #file_path=r"C:\Users\Deepthi V\Documents\pp_task1\src\sales_transactions_nested.json"
        with open(file,'wb') as local_file:
             ctx.download(local_file)
             ctx.execute_query()
             df=pd.Dataframe('local_file')
             print("extract done")
             print(df.show())
             return df




