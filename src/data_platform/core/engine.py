from data_platform.core.etl.extract import run_extract
from data_platform.core.etl.transform import run_transform
from data_platform.core.etl.load import run_load

def run_pipeline(config):
    print("[INFO] Extract...")
    df = run_extract(config)

    print("[INFO] Transform...")
    df = run_transform(df)

    print("[INFO] Load...")
    run_load(df, config)

    print("[SUCCESS] Pipeline completata")