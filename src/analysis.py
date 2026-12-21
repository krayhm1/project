import numpy as np
from load_data import load_csv

def v_chislo(s):
    if s == "":
        return 0.0
    return float(s)

def sum_stolb(rows, col):
    total = 0.0
    for row in rows:
        total = total + v_chislo(row[col])
    return total

def avg_stolb(rows, col):
    total = sum_stolb(rows, col)
    return total / len(rows)

def odobr_raion(rows):
    d = {}
    for row in rows:
        if row["Loan_Status"] == "Y":
            area = row["Property_Area"]
            if area in d:
                d[area] = d[area] + 1
            else:
                d[area] = 1
    return d

def max_kat(d):
    best = ""
    best_val = -1
    for key in d:
        if d[key] > best_val:
            best_val = d[key]
            best = key
    return best

def sum_srok(rows):
    d = {}
    for row in rows:
        t = v_chislo(row["Loan_Amount_Term"])
        if t == 0:
            continue
        t = int(t)
        val = v_chislo(row["LoanAmount"])
        if t in d:
            d[t] = d[t] + val
        else:
            d[t] = val
    return d


def main():
    rows = load_csv("data/train.csv")

    n = len(rows)
    summa_dohod = sum_stolb(rows, "ApplicantIncome")
    sred_dohod = avg_stolb(rows, "ApplicantIncome")

    odobr = odobr_raion(rows)
    top_raion = max_kat(odobr)

    sum_po_sroku = sum_srok(rows)

    print("Строк в файле:", n)
    print("Сумма дохода заявителей:", round(summa_dohod, 2))
    print("Средний доход заявителя:", round(sred_dohod, 2))
    print("Район с наибольшим числом одобрений:", top_raion)
    print("Сумма кредитов по срокам:")
    for t in sorted(sum_po_sroku):
        print(" ", t, "мес:", round(sum_po_sroku[t], 2))


if __name__ == "__main__":
    main()
