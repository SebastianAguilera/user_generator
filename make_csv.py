import csv
import random
from faker import Faker
from multiprocessing import Pool, cpu_count, set_start_method
import time


n = 2_000_000
batch_size = 250_000
output_file = 'users.csv'
edades = list(range(18, 81))
countris = ['USA', 'Canada', 'UK', 'Australia', 'Germany', 'France', 'Spain', 'Italy', 'Brazil', 'India', 'Argentina', 'Mexico']

faker = None

def init_worker(seed):
    global faker
    faker = Faker()
    faker.seed_instance(seed)

def generar_bloque(args):
    start, end = args
    buffer = []
    for i in range(start, end):
        profile = faker.simple_profile()
        name = profile['name']
        email = profile['mail']
        age = random.choice(edades)
        country = random.choice(countris)
        buffer.append([i, name, email, age, country])
    return buffer

if __name__ == "__main__":
    set_start_method('fork')
    bloques = [(i, min(i + batch_size, n + 1)) for i in range(1, n + 1, batch_size)]

    print(f"Usando {cpu_count()} procesos con método fork")
    t0 = time.time()

    with Pool(processes=cpu_count(), initializer=init_worker, initargs=(42,)) as pool:
        resultados = pool.imap_unordered(generar_bloque, bloques)

        print("Escribiendo archivo CSV...")
        with open(output_file, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['id', 'name', 'email', 'age', 'country'])
            for bloque in resultados:   # <- ahora sí, se va generando y escribiendo en streaming
                writer.writerows(bloque)

    t1 = time.time()
    print(f"\nTiempo total: {round(t1 - t0, 2)} segundos")
