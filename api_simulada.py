import pandas as pd

def obtener_api_simulada():
    api_response = {
        'status': 'success',
        'data': [
            {'id': 201, 'producto': 'Webcam', 'stock': 15},
            {'id': 202, 'producto': 'Micrófono', 'stock': 8}
        ]
    }
    return pd.DataFrame(api_response['data'])
