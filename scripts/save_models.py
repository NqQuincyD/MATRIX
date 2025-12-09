import pandas as pd
import numpy as np
import joblib
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.cluster import KMeans
import pulp

print("Loading dataset and training models...")

df = pd.read_csv('zimbabwe_education_resource_dataset.csv')

le_province = LabelEncoder()
le_location = LabelEncoder()
le_school_type = LabelEncoder()
le_infrastructure = LabelEncoder()
le_resources = LabelEncoder()
le_performance = LabelEncoder()

df['province_encoded'] = le_province.fit_transform(df['province'])
df['location_encoded'] = le_location.fit_transform(df['location_type'])
df['school_type_encoded'] = le_school_type.fit_transform(df['school_type'])
df['infrastructure_encoded'] = le_infrastructure.fit_transform(df['infrastructure_condition'])
df['resources_encoded'] = le_resources.fit_transform(df['resource_availability'])
df['performance_encoded'] = le_performance.fit_transform(df['academic_performance'])

df['resource_efficiency'] = df['pass_rate'] / (df['resource_gap_score'] + 1)
df['teacher_adequacy'] = np.where(df['teacher_student_ratio'] >= 0.08, 1, 0)
df['budget_efficiency'] = df['pass_rate'] / (df['budget_per_student'] / 100)
df['infrastructure_adequacy'] = np.where(df['infrastructure_score'] >= 3, 1, 0)

feature_columns = ['enrollment', 'teacher_count', 'teacher_student_ratio', 'classroom_count',
                  'annual_budget', 'budget_per_student', 'equipment_availability_percent',
                  'internet_availability_percent', 'distance_to_town_km', 'population_growth_rate',
                  'local_economic_index', 'province_encoded', 'location_encoded', 'school_type_encoded']

X = df[feature_columns]
y_resource = df['resources_encoded']
y_pass_rate = df['pass_rate']

X_train, X_test, y_resource_train, y_resource_test = train_test_split(X, y_resource, test_size=0.2, random_state=42)
_, _, y_pass_rate_train, y_pass_rate_test = train_test_split(X, y_pass_rate, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

rf_resource = RandomForestClassifier(n_estimators=100, random_state=42)
rf_resource.fit(X_train_scaled, y_resource_train)

rf_performance = RandomForestRegressor(n_estimators=100, random_state=42)
rf_performance.fit(X_train_scaled, y_pass_rate_train)

future_features = ['enrollment', 'population_growth_rate', 'local_economic_index', 
                  'infrastructure_score', 'teacher_student_ratio', 'budget_per_student']

X_future = df[future_features]
y_future_enrollment = df['enrollment'] * (1 + df['population_growth_rate'] / 100)

X_future_train, X_future_test, y_future_train, y_future_test = train_test_split(
    X_future, y_future_enrollment, test_size=0.2, random_state=42)

scaler_future = StandardScaler()
X_future_train_scaled = scaler_future.fit_transform(X_future_train)

gb_enrollment = GradientBoostingRegressor(n_estimators=100, random_state=42)
gb_enrollment.fit(X_future_train_scaled, y_future_train)

cluster_features = ['enrollment', 'teacher_student_ratio', 'budget_per_student', 'pass_rate', 
                   'dropout_rate', 'equipment_availability_percent', 'infrastructure_score']

X_cluster = df[cluster_features]
scaler_cluster = StandardScaler()
X_cluster_scaled = scaler_cluster.fit_transform(X_cluster)

kmeans = KMeans(n_clusters=4, random_state=42)
kmeans.fit(X_cluster_scaled)

print("Saving models and encoders...")

joblib.dump(rf_resource, 'models/resource_classifier.pkl')
joblib.dump(rf_performance, 'models/performance_regressor.pkl')
joblib.dump(gb_enrollment, 'models/enrollment_predictor.pkl')
joblib.dump(kmeans, 'models/cluster_model.pkl')

joblib.dump(scaler, 'models/feature_scaler.pkl')
joblib.dump(scaler_future, 'models/future_scaler.pkl')
joblib.dump(scaler_cluster, 'models/cluster_scaler.pkl')

joblib.dump(le_province, 'models/province_encoder.pkl')
joblib.dump(le_location, 'models/location_encoder.pkl')
joblib.dump(le_school_type, 'models/school_type_encoder.pkl')
joblib.dump(le_infrastructure, 'models/infrastructure_encoder.pkl')
joblib.dump(le_resources, 'models/resources_encoder.pkl')
joblib.dump(le_performance, 'models/performance_encoder.pkl')

df.to_csv('data/processed_dataset.csv', index=False)

with open('models/feature_columns.pkl', 'wb') as f:
    pickle.dump(feature_columns, f)

with open('models/future_features.pkl', 'wb') as f:
    pickle.dump(future_features, f)

with open('models/cluster_features.pkl', 'wb') as f:
    pickle.dump(cluster_features, f)

print("Models saved successfully!")
print("Files created:")
print("- models/resource_classifier.pkl")
print("- models/performance_regressor.pkl")
print("- models/enrollment_predictor.pkl")
print("- models/cluster_model.pkl")
print("- models/feature_scaler.pkl")
print("- models/future_scaler.pkl")
print("- models/cluster_scaler.pkl")
print("- models/province_encoder.pkl")
print("- models/location_encoder.pkl")
print("- models/school_type_encoder.pkl")
print("- models/infrastructure_encoder.pkl")
print("- models/resources_encoder.pkl")
print("- models/performance_encoder.pkl")
print("- models/feature_columns.pkl")
print("- models/future_features.pkl")
print("- models/cluster_features.pkl")
print("- data/processed_dataset.csv")
