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

def avg_obraz(rows):
    sums = {}
    counts = {}
    for row in rows:
        edu = row["Education"]
        inc = v_chislo(row["ApplicantIncome"])
        if edu in sums:
            sums[edu] = sums[edu] + inc
            counts[edu] = counts[edu] + 1
        else:
            sums[edu] = inc
            counts[edu] = 1
    result = {}
    for edu in sums:
        result[edu] = sums[edu] / counts[edu]
    return result


def avg_otn(rows):
    total = 0.0
    count = 0
    for row in rows:
        inc = v_chislo(row["ApplicantIncome"])
        loan = v_chislo(row["LoanAmount"])
        if inc > 0:
            total = total + loan / inc
            count = count + 1
    return total / count

def main():
    rows = load_csv("data/train.csv")

    n = len(rows)
    summa_dohod = sum_stolb(rows, "ApplicantIncome")
    sred_dohod = avg_stolb(rows, "ApplicantIncome")

    odobr = odobr_raion(rows)
    top_raion = max_kat(odobr)

    sum_po_sroku = sum_srok(rows)
    sred_po_obraz = avg_obraz(rows)
    sred_otn = avg_otn(rows)

    print("Строк в файле:", n)
    print("Сумма дохода заявителей:", round(summa_dohod, 2))
    print("Средний доход заявителя:", round(sred_dohod, 2))
    print("Район с наибольшим числом одобрений:", top_raion)
    print("Сумма кредитов по срокам:")
    for t in sorted(sum_po_sroku):
        print(" ", t, "мес:", round(sum_po_sroku[t], 2))
    print("Средний доход Graduate:", round(sred_po_obraz.get("Graduate", 0), 2))
    print("Средний доход Not Graduate:", round(sred_po_obraz.get("Not Graduate", 0), 2))
    print("Среднее отношение кредита к доходу:", round(sred_otn, 2))


    with open("results/answers.txt", "w", encoding="utf-8") as f:
        f.write("Строк в файле: " + str(n) + "\n")
        f.write("Сумма дохода заявителей: " + str(round(summa_dohod, 2)) + "\n")
        f.write("Средний доход заявителя: " + str(round(sred_dohod, 2)) + "\n")
        f.write("Район с наибольшим числом одобрений: " + top_raion + "\n")
        f.write("Сумма кредитов по срокам:\n")
        for t in sorted(sum_po_sroku):
            f.write("  " + str(t) + " мес: " + str(round(sum_po_sroku[t], 2)) + "\n")
        f.write("Средний доход Graduate: " + str(round(sred_po_obraz.get("Graduate", 0), 2)) + "\n")
        f.write("Средний доход Not Graduate: " + str(round(sred_po_obraz.get("Not Graduate", 0), 2)) + "\n")
        f.write("Среднее отношение кредита к доходу: " + str(round(sred_otn, 2)) + "\n")


    incomes = []
    for row in rows:
        incomes.append(v_chislo(row["ApplicantIncome"]))
    values = np.array(incomes)

    print("\nNumPy:")
    print('',values.shape)
    print('',values.mean(), values.max())

    above_average = values[values > values.mean()]
    print('',len(above_average))

    loans = []
    for row in rows:
        loans.append(v_chislo(row["LoanAmount"]))
    loan_values = np.array(loans)

    pairs = []
    for i in range(len(values)):
        pairs.append([values[i], loan_values[i]])
    table = np.array(pairs)

    print('',table.shape)
    print('',table[:3, :2])


if __name__ == "__main__":
    main()
