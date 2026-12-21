def load_csv(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    headers = lines[0].split(",")
    rows = []

    for line in lines[1:]:
        if not line.strip():
            continue

        values = line.split(",")
        row = {}

        for i in range(len(headers)):
            if i < len(values):
                row[headers[i]] = values[i].strip()
            else:
                row[headers[i]] = ""

        rows.append(row)

    return rows


if __name__ == "__main__":
    data = load_csv("data/train.csv")
    print("Строк прочитано:", len(data))
    print("Первая строка:", data[0])