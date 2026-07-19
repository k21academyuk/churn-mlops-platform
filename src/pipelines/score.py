import mlflow.pyfunc, pandas as pd, yaml
CONFIG = yaml.safe_load(open('config/config.yaml'))
name = CONFIG['model']['registry_name']
model = mlflow.pyfunc.load_model(f'models:/{name}@champion')
df = pd.read_csv(CONFIG['data']['raw_path']).drop(columns=['churnflag'], errors='ignore')
# (In a real repo: import clean_dataset/build_features from src/ and apply them here.)
out = df.copy()
out['churn_probability'] = model.predict(df)
out.to_csv('data/processed/scored_customers.csv', index=False)
print('Scored', len(out), 'rows -> data/processed/scored_customers.csv')
