"""Calculate stock replenishment from a synthetic inventory snapshot."""
import argparse
import csv
import sys

FIELDS = ("sku", "on_hand", "incoming", "daily_sales", "lead_days", "buffer")


def plan(rows):
    seen = set()
    for line, row in enumerate(rows, 2):
        sku = row["sku"].strip()
        if not sku or sku in seen:
            raise ValueError(f"line {line}: missing or duplicate SKU")
        seen.add(sku)
        try:
            on_hand, incoming, sales, lead, buffer = (
                int(row[field]) for field in FIELDS[1:]
            )
        except ValueError as error:
            raise ValueError(f"line {line}: expected whole numbers") from error
        if min(on_hand, incoming, sales, lead, buffer) < 0:
            raise ValueError(f"line {line}: quantities must be nonnegative")
        target = sales * lead + buffer
        yield sku, target, max(0, target - on_hand - incoming)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory")
    args = parser.parse_args()
    try:
        with open(args.inventory, newline="", encoding="utf-8") as source:
            reader = csv.DictReader(source, strict=True)
            if tuple(reader.fieldnames or ()) != FIELDS:
                raise ValueError("unexpected CSV header")
            rows = []
            for line, row in enumerate(reader, 2):
                if None in row or None in row.values():
                    raise ValueError(f"line {line}: wrong number of columns")
                rows.append(row)
            recommendations = list(plan(rows))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"{error}\n")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("sku", "target_stock", "order_units"))
    writer.writerows(recommendations)


if __name__ == "__main__":
    main()
