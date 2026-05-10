import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
import os

# NSL-KDD Column Names
columns = [
    'duration', 'protocol_type', 'service', 'flag', 'src_bytes', 'dst_bytes', 'land',
    'wrong_fragment', 'urgent', 'hot', 'num_failed_logins', 'logged_in', 'num_compromised',
    'root_shell', 'su_attempted', 'num_root', 'num_file_creations', 'num_shells',
    'num_access_files', 'num_outbound_cmds', 'is_host_login', 'is_guest_login', 'count',
    'srv_count', 'serror_rate', 'srv_serror_rate', 'rerror_rate', 'srv_rerror_rate',
    'same_srv_rate', 'diff_srv_rate', 'srv_diff_host_rate', 'dst_host_count',
    'dst_host_srv_count', 'dst_host_same_srv_rate', 'dst_host_diff_srv_rate',
    'dst_host_same_src_port_rate', 'dst_host_srv_diff_host_rate', 'dst_host_serror_rate',
    'dst_host_srv_serror_rate', 'dst_host_rerror_rate', 'dst_host_srv_rerror_rate', 'label', 'difficulty_level'
]

def generate_synthetic_data(num_samples=1000):
    """Generates synthetic NSL-KDD like data for demonstration."""
    data = []
    labels = ['normal', 'neptune', 'satan', 'ipsweep', 'portsweep', 'smurf', 'nmap', 'back', 'teardrop', 'warezclient']
    
    for _ in range(num_samples):
        row = [
            np.random.randint(0, 100), # duration
            np.random.choice(['tcp', 'udp', 'icmp']), # protocol_type
            np.random.choice(['http', 'smtp', 'ftp', 'private', 'domain_u', 'other']), # service
            np.random.choice(['SF', 'S0', 'REJ', 'RSTR']), # flag
            np.random.randint(0, 5000), # src_bytes
            np.random.randint(0, 5000), # dst_bytes
            0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, # middle binary features
            np.random.randint(0, 255), # count
            np.random.randint(0, 255), # srv_count
            np.random.random(), np.random.random(), np.random.random(), np.random.random(), # rates
            np.random.random(), np.random.random(), np.random.random(), # rates
            np.random.randint(0, 255), # dst_host_count
            np.random.randint(0, 255), # dst_host_srv_count
            np.random.random(), np.random.random(), np.random.random(), # host rates
            np.random.random(), np.random.random(), np.random.random(), # host rates
            np.random.random(), np.random.random(), # host rates
            np.random.choice(labels), # label
            np.random.randint(0, 21) # difficulty
        ]
        data.append(row)
    
    df = pd.DataFrame(data, columns=columns)
    if not os.path.exists('data'):
        os.makedirs('data')
    df.to_csv('data/kdd_train.csv', index=False)
    return df

def preprocess_data(df):
    # Group labels into 5 main categories as per project requirements
    # DoS, Probe, R2L, U2R, Normal
    attack_map = {
        'normal': 'normal',
        'neptune': 'dos', 'back': 'dos', 'land': 'dos', 'pod': 'dos', 'smurf': 'dos', 'teardrop': 'dos', 'mailbomb': 'dos', 'apache2': 'dos', 'processtable': 'dos', 'udpstorm': 'dos',
        'ipsweep': 'probe', 'nmap': 'probe', 'portsweep': 'probe', 'satan': 'probe', 'mscan': 'probe', 'saint': 'probe',
        'ftp_write': 'r2l', 'guess_passwd': 'r2l', 'imap': 'r2l', 'multihop': 'r2l', 'phf': 'r2l', 'spy': 'r2l', 'warezclient': 'r2l', 'warezmaster': 'r2l', 'sendmail': 'r2l', 'named': 'r2l', 'snmpgetattack': 'r2l', 'snmpguess': 'r2l', 'xlock': 'r2l', 'xsnoop': 'r2l', 'worm': 'r2l',
        'buffer_overflow': 'u2r', 'loadmodule': 'u2r', 'perl': 'u2r', 'rootkit': 'u2r', 'httptunnel': 'u2r', 'ps': 'u2r', 'sqlattack': 'u2r', 'xterm': 'u2r'
    }
    
    df['attack_class'] = df['label'].map(lambda x: attack_map.get(x, 'other'))
    
    # Drop unnecessary columns
    df = df.drop(['label', 'difficulty_level'], axis=1)
    
    # Encode categorical features
    categorical_cols = ['protocol_type', 'service', 'flag']
    le_dict = {}
    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        le_dict[col] = le
        
    return df, le_dict

if __name__ == "__main__":
    df = generate_synthetic_data()
    print("Synthetic data generated.")
    processed_df, encoders = preprocess_data(df)
    print("Data preprocessed successfully.")
