import time
import collections
import pandas as pd

input_path = "archivo.txt" 
output_rdd_path = "salida_wordcount_rdd.txt"
output_df_path = "salida_wordcount_df.csv"

#######################
## WORDCOUNT CON RDD ##
#######################

start_rdd = time.time()

with open(input_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

words = []
for line in lines:
    words.extend(line.strip().split())

word_counts_rdd = {}
for word in words:
    word = word.lower()
    word_counts_rdd[word] = word_counts_rdd.get(word, 0) + 1

## guarda el texto 
with open(output_rdd_path, "w", encoding="utf-8") as f:
    for word, count in word_counts_rdd.items():
        f.write(f"{word}\t{count}\n")

end_rdd = time.time()
rdd_time = end_rdd - start_rdd

##############################
## WORDCOUNT CON DATAFRAMES ##
##############################

start_df = time.time()

df = pd.DataFrame(words, columns=["word"])
df["word"] = df["word"].str.lower()
word_counts_df = df["word"].value_counts().reset_index()
word_counts_df.columns = ["word", "count"]

## guarda el texto
word_counts_df.to_csv(output_df_path, index=False)

end_df = time.time()
df_time = end_df - start_df

##############################
##Comparacion de rendimiento##
##############################

print("Tiempos calculados")
print(f"RDD: {rdd_time} segundos")
print(f"DataFrame: {df_time} segundos")

if df_time > 0:
    speedup = rdd_time / df_time
    print(f"Speedup relativo (RDD / DF): {speedup:}x")

