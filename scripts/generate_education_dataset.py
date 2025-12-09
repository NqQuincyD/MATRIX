import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import csv

# Initialize Faker with English locale
fake = Faker(['en_US'])

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Zimbabwe provinces
provinces = [
    'Harare', 'Bulawayo', 'Manicaland', 'Mashonaland Central', 
    'Mashonaland East', 'Mashonaland West', 'Masvingo', 
    'Matabeleland North', 'Matabeleland South', 'Midlands'
]

# School types
school_types = ['Primary', 'Secondary', 'Combined']

# Urban/Rural classification
location_types = ['Urban', 'Rural']

# Infrastructure conditions
infrastructure_conditions = ['Excellent', 'Good', 'Fair', 'Poor', 'Critical']

# Resource availability levels
resource_levels = ['Adequate', 'Insufficient', 'Critical']

# Academic performance levels
performance_levels = ['Excellent', 'Good', 'Average', 'Below Average', 'Poor']

def generate_realistic_relationships():
    """Generate realistic relationships between variables"""
    data = []
    
    for i in range(10000):
        # Basic school information
        province = random.choice(provinces)
        location_type = random.choice(location_types)
        school_type = random.choice(school_types)
        
        # Generate realistic coordinates for Zimbabwe
        if location_type == 'Urban':
            # Urban areas have better coordinates
            latitude = random.uniform(-17.5, -17.0) if province == 'Harare' else random.uniform(-20.0, -15.0)
            longitude = random.uniform(30.0, 31.5) if province == 'Harare' else random.uniform(28.0, 33.0)
        else:
            # Rural areas are more spread out
            latitude = random.uniform(-22.0, -15.0)
            longitude = random.uniform(25.0, 33.0)
        
        # Student enrollment (realistic for Zimbabwe schools)
        if school_type == 'Primary':
            enrollment = random.randint(50, 800)
        elif school_type == 'Secondary':
            enrollment = random.randint(30, 600)
        else:  # Combined
            enrollment = random.randint(100, 1200)
        
        # Teacher count (realistic teacher-student ratios)
        if location_type == 'Urban':
            teacher_student_ratio = random.uniform(0.08, 0.12)  # Better ratios in urban
        else:
            teacher_student_ratio = random.uniform(0.05, 0.10)  # Worse ratios in rural
        
        teacher_count = max(1, int(enrollment * teacher_student_ratio))
        
        # Infrastructure (rural schools typically have worse infrastructure)
        if location_type == 'Rural':
            infrastructure_weights = [0.05, 0.15, 0.30, 0.35, 0.15]  # More likely to be poor
        else:
            infrastructure_weights = [0.20, 0.35, 0.30, 0.13, 0.02]  # More likely to be good
        
        infrastructure_condition = np.random.choice(infrastructure_conditions, p=infrastructure_weights)
        
        # Classroom count (should be reasonable for enrollment)
        if infrastructure_condition in ['Excellent', 'Good']:
            classroom_count = max(1, int(enrollment / random.uniform(25, 35)))
        else:
            classroom_count = max(1, int(enrollment / random.uniform(40, 60)))
        
        # Sanitation facilities
        if infrastructure_condition in ['Excellent', 'Good']:
            sanitation_condition = random.choice(['Excellent', 'Good'])
        else:
            sanitation_condition = random.choice(['Fair', 'Poor', 'Critical'])
        
        # Resource availability (correlated with location and infrastructure)
        if location_type == 'Urban' and infrastructure_condition in ['Excellent', 'Good']:
            resource_weights = [0.4, 0.4, 0.2]
        elif location_type == 'Rural' or infrastructure_condition in ['Poor', 'Critical']:
            resource_weights = [0.1, 0.3, 0.6]
        else:
            resource_weights = [0.2, 0.5, 0.3]
        
        resource_availability = np.random.choice(resource_levels, p=resource_weights)
        
        # Budget allocation (higher for urban, better infrastructure)
        base_budget = enrollment * random.uniform(50, 150)  # Base per student budget
        
        if location_type == 'Urban':
            budget_multiplier = random.uniform(1.2, 1.8)
        else:
            budget_multiplier = random.uniform(0.6, 1.2)
        
        if infrastructure_condition in ['Poor', 'Critical']:
            budget_multiplier *= random.uniform(0.7, 0.9)
        
        annual_budget = base_budget * budget_multiplier
        
        # Academic performance (correlated with resources and teacher ratio)
        if resource_availability == 'Adequate' and teacher_student_ratio > 0.08:
            performance_weights = [0.3, 0.4, 0.2, 0.08, 0.02]
        elif resource_availability == 'Critical' or teacher_student_ratio < 0.06:
            performance_weights = [0.02, 0.08, 0.2, 0.4, 0.3]
        else:
            performance_weights = [0.1, 0.3, 0.4, 0.15, 0.05]
        
        academic_performance = np.random.choice(performance_levels, p=performance_weights)
        
        # Pass rate (correlated with performance level)
        if academic_performance == 'Excellent':
            pass_rate = random.uniform(85, 98)
        elif academic_performance == 'Good':
            pass_rate = random.uniform(70, 85)
        elif academic_performance == 'Average':
            pass_rate = random.uniform(50, 70)
        elif academic_performance == 'Below Average':
            pass_rate = random.uniform(30, 50)
        else:  # Poor
            pass_rate = random.uniform(10, 30)
        
        # Dropout rate (inversely correlated with performance)
        if academic_performance == 'Excellent':
            dropout_rate = random.uniform(1, 5)
        elif academic_performance == 'Good':
            dropout_rate = random.uniform(3, 8)
        elif academic_performance == 'Average':
            dropout_rate = random.uniform(5, 15)
        elif academic_performance == 'Below Average':
            dropout_rate = random.uniform(10, 25)
        else:  # Poor
            dropout_rate = random.uniform(20, 40)
        
        # Equipment availability
        if resource_availability == 'Adequate':
            equipment_availability = random.uniform(70, 95)
        elif resource_availability == 'Insufficient':
            equipment_availability = random.uniform(40, 70)
        else:  # Critical
            equipment_availability = random.uniform(10, 40)
        
        # Internet connectivity
        if location_type == 'Urban':
            internet_availability = random.uniform(60, 90)
        else:
            internet_availability = random.uniform(10, 50)
        
        # Distance to nearest town (km)
        if location_type == 'Urban':
            distance_to_town = random.uniform(0, 5)
        else:
            distance_to_town = random.uniform(5, 100)
        
        # Population growth rate (affects future enrollment)
        population_growth_rate = random.uniform(-2, 5)  # Can be negative due to migration
        
        # Economic indicators
        local_economic_index = random.uniform(0.3, 1.0)  # 0.3 = poor, 1.0 = good
        
        # Create school record
        record = {
            'school_id': f'SCH_{i+1:05d}',
            'school_name': fake.company() + ' ' + school_type + ' School',
            'province': province,
            'district': fake.city(),
            'location_type': location_type,
            'school_type': school_type,
            'latitude': round(latitude, 6),
            'longitude': round(longitude, 6),
            'enrollment': enrollment,
            'teacher_count': teacher_count,
            'teacher_student_ratio': round(teacher_student_ratio, 4),
            'classroom_count': classroom_count,
            'infrastructure_condition': infrastructure_condition,
            'sanitation_condition': sanitation_condition,
            'resource_availability': resource_availability,
            'annual_budget': round(annual_budget, 2),
            'budget_per_student': round(annual_budget / enrollment, 2),
            'academic_performance': academic_performance,
            'pass_rate': round(pass_rate, 2),
            'dropout_rate': round(dropout_rate, 2),
            'equipment_availability_percent': round(equipment_availability, 2),
            'internet_availability_percent': round(internet_availability, 2),
            'distance_to_town_km': round(distance_to_town, 2),
            'population_growth_rate': round(population_growth_rate, 2),
            'local_economic_index': round(local_economic_index, 3),
            'data_collection_date': fake.date_between(start_date='-2y', end_date='today').strftime('%Y-%m-%d'),
            'last_update': fake.date_between(start_date='-6m', end_date='today').strftime('%Y-%m-%d')
        }
        
        data.append(record)
    
    return data

# Generate the dataset
print("Generating Zimbabwe Education Resource Dataset...")
dataset = generate_realistic_relationships()

# Create DataFrame
df = pd.DataFrame(dataset)

# Add some calculated fields
df['resource_gap_score'] = df.apply(lambda x: 
    100 - (x['equipment_availability_percent'] * 0.3 + 
           x['internet_availability_percent'] * 0.2 + 
           (x['teacher_student_ratio'] * 1000) * 0.3 + 
           (x['budget_per_student'] / 100) * 0.2), axis=1)

df['performance_score'] = df['academic_performance'].map({
    'Excellent': 5, 'Good': 4, 'Average': 3, 'Below Average': 2, 'Poor': 1
})

df['infrastructure_score'] = df['infrastructure_condition'].map({
    'Excellent': 5, 'Good': 4, 'Fair': 3, 'Poor': 2, 'Critical': 1
})

# Save to CSV
output_file = 'zimbabwe_education_resource_dataset.csv'
df.to_csv(output_file, index=False)

print(f"Dataset generated successfully!")
print(f"File saved as: {output_file}")
print(f"Total records: {len(df)}")
print(f"Columns: {len(df.columns)}")

# Display basic statistics
print("\nDataset Overview:")
print("=" * 50)
print(f"Provinces covered: {df['province'].nunique()}")
print(f"Urban schools: {len(df[df['location_type'] == 'Urban'])}")
print(f"Rural schools: {len(df[df['location_type'] == 'Rural'])}")
print(f"Primary schools: {len(df[df['school_type'] == 'Primary'])}")
print(f"Secondary schools: {len(df[df['school_type'] == 'Secondary'])}")
print(f"Combined schools: {len(df[df['school_type'] == 'Combined'])}")

print("\nResource Availability Distribution:")
print(df['resource_availability'].value_counts())

print("\nAcademic Performance Distribution:")
print(df['academic_performance'].value_counts())

print("\nInfrastructure Condition Distribution:")
print(df['infrastructure_condition'].value_counts())

print("\nSample Data:")
print(df.head())

print(f"\nDataset ready for use in the Optimised Resource Intelligence Matrix model!")
