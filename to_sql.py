import pandas as pd
import sqlite3
import os

# 1. Дефинираме файловете
sofia_file = 'imoti_sofia&outskirts_cleaned.csv'
plovdiv_file = 'imoti_plovdiv.csv' # Увери се, че името е точно такова

# Проверка дали файловете съществуват
if not os.path.exists(sofia_file) or not os.path.exists(plovdiv_file):
    print("ГРЕШКА: Някой от CSV файловете липсва!")
    exit()

print("Четене на данните...")
df_sofia = pd.read_csv(sofia_file)
df_plovdiv = pd.read_csv(plovdiv_file)

# 2. Добавяме колона за всеки случай (ако scraper-ът не я е сложил правилно)
# Ако в CSV-то вече има колона 'City', тези редове може да са излишни, 
# но е добра застраховка, за да са унифицирани имената.
df_sofia['City'] = 'София'
df_plovdiv['City'] = 'Пловдив'

# 3. СЛЕПВАНЕ (Concatenation)
# Това прави една голяма таблица от двете малки
df_all = pd.concat([df_sofia, df_plovdiv], ignore_index=True)

print(f"Общо записи след обединението: {len(df_all)}")

# 4. Връзка към базата (Ползваме същата база)
db_name = 'imotiSofia.db' # Можеш да я прекръстиш на 'imotiBulgaria.db' ако искаш
conn = sqlite3.connect(db_name)

# 5. Записваме в НОВА обща таблица
# Кръщаваме я 'all_properties', за да се знае, че е обща
df_all.to_sql('all_properties', conn, if_exists='replace', index=False)

conn.close()
print(f"Готово! Данните са в таблица 'all_properties' в {db_name}")