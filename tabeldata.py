import json
import pandas as pd

def visualisasikan_data_json(nama_file):
    try:
        pd.set_option('display.max_rows', None)
        pd.set_option('display.max_columns', None)
        pd.set_option('display.width', 120)

        with open(nama_file, 'r', encoding='utf-8') as f:
            data_bencana = json.load(f)

        kunci_data = [
            'api_bmkg',
            'database_bnpb',
            'laporan_langsung_masyarakat',
            'sensor_iot'
        ]

        for kunci in kunci_data:
            if kunci in data_bencana and data_bencana[kunci]:
                kunci_utama = list(data_bencana[kunci].keys())[-1]
                data_list = data_bencana[kunci][kunci_utama]

                df = pd.DataFrame(data_list)

                judul = f"--- TABEL DATA {kunci.replace('_', ' ').upper()} ---"
                print(judul)
                print(df)
                print("\n" + "="*len(judul) + "\n")
            else:
                print(f"Data untuk '{kunci}' tidak ditemukan atau kosong di file JSON.\n")

    except FileNotFoundError:
        print(f"Error: File '{nama_file}' tidak ditemukan.")
    except Exception as e:
        print(f"Terjadi error: {e}")

if __name__ == "__main__":
    nama_file_json = "Rosliana_V3925057.json"
    visualisasikan_data_json(nama_file_json)