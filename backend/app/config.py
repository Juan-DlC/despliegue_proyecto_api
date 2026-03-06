import os

# En Docker, las variables ya están en el entorno, así que os.getenv las leerá directamente
DATABASE = {
    'dialect': 'postgresql',
    'driver': 'psycopg2',
    'username': os.getenv('POSTGRES_USER', 'postgres'),
    'password': os.getenv('POSTGRES_PASSWORD', 'password'),
    'host': os.getenv('POSTGRES_HOST', 'postgres'),
    'port': os.getenv('POSTGRES_PORT', '5432'),
    'database': os.getenv('POSTGRES_DB', 'ecommerce'),
}