import subprocess

def test_recon_runs():
    subprocess.check_call(['python', 'recon.py', 'bank.csv', 'ledger.csv'])
