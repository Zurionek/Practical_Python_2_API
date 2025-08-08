import requests
import json
import sys

BASE_URL = "https://py10-day2-577570284557.europe-west1.run.app"
GET_TABLES_ENDPOINT = "/ex5/get-tables" #Method get
GET_COLUMNS_ENDPOINT = "/ex5/get-columns" #Method post
GET_ROW_COUNT = "/ex5/get-row-count" #Method post
GET_ENTRY = "/ex5/get-entry" #Method post

def get_tables():
    url_get_tables = f"{BASE_URL}{GET_TABLES_ENDPOINT}"
    response = requests.get(url_get_tables)
    response.raise_for_status()
    return response.json()

def get_columns(table_name):
    url_get_colums = f"{BASE_URL}{GET_COLUMNS_ENDPOINT}"
    header = {"table": table_name}
    response = requests.post(url_get_colums, json = header)
    response.raise_for_status()
    return response.json()

def get_row_count(table_name):
    url_get_row_count = f"{BASE_URL}{GET_ROW_COUNT}"
    header = {"table": table_name}
    response = requests.post(url_get_row_count, json = header)
    response.raise_for_status()
    data = response.json()
    return data["row_count"] if isinstance(data, dict) else data

def get_entry(table_name, row, column):
    url_get_entry = f"{BASE_URL}{GET_ENTRY}"
    header = {"table": table_name, "row": row, "column": column}
    response = requests.post(url_get_entry, json = header)
    response.raise_for_status()
    data = response.json()
    return data["entry"] if isinstance(data, dict) else data

if __name__ == "__main__":
    try:
        flag_chars = []
        flag_indexes = []
        tables = get_tables()
        print("Available tables:", ",".join(tables))

        for table in tables:
            columns = get_columns(table)
            rows_in_table = get_row_count(table)
            print(
                f"Columns in table '{table}': "
                f"{', '.join(columns)}."
                f" Rows in table: '{rows_in_table}'"
            )

            for column in columns:
                for i in range(int(rows_in_table)):
                    print(get_entry(table, i, column))
                    if table == 'flag':
                        if column == 'character':
                            char_code = get_entry(table, i, column)
                            flag_chars.append(char_code)
                        elif column == 'index':
                            index_code = get_entry(table, i, column)
                            flag_indexes.append(index_code)

        sorted_flag = [char for index, char in sorted(zip(flag_indexes,flag_chars))]
        print(''.join(sorted_flag))

    except requests.HTTPError as err:
        print("HTTP Error:", err.response.status_code, err.response.text, file=sys.stderr)
    except requests.RequestException as err:
        print("Connection Error:", err, file=sys.stderr)
    except Exception as err:
        print("Unexpected Error:", err, file=sys.stderr)