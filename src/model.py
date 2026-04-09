from pgmpy.models import DiscreteBayesianNetwork

def create_model():
    model = DiscreteBayesianNetwork([
        ('Age', 'BMI'),
        ('Age', 'Glucose'),
        ('Pregnancies', 'BMI'),
        ('Pregnancies', 'Glucose'),
        ('BMI', 'BloodPressure'),
        ('BMI', 'Diabetes'),
        ('Glucose', 'Insulin'),
        ('Glucose', 'Diabetes'),
        ('Insulin', 'Diabetes'),
        ('Pedigree', 'Diabetes')
    ])
    return model