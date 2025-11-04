import csv, sys

def load_csv(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def s(amount): return round(float(amount), 2)

def main(bank_csv, ledger_csv):
    bank = load_csv(bank_csv)
    ledg = load_csv(ledger_csv)
    bank_sum = sum(s(r['amount']) for r in bank)
    ledg_sum = sum(s(r['amount']) for r in ledg)
    print(f"Bank total: {bank_sum:.2f}, Ledger total: {ledg_sum:.2f}")
    b_set = {(r['date'], r['description'], s(r['amount'])) for r in bank}
    l_set = {(r['date'], r['description'], s(r['amount'])) for r in ledg}
    only_bank = b_set - l_set
    only_ledger = l_set - b_set
    print('Only in bank:', len(only_bank))
    print('Only in ledger:', len(only_ledger))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
