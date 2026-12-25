import io
import re


def read_rules(path):
    rules, colors = {}, {}
    with io.open(path, encoding="utf-8-sig") as stream:
        if next(stream).strip() != "category,subcategory,layer,aci,cut_layer,cut_aci":
            raise ValueError("Unexpected layer header")
        for line in stream:
            if not line.strip():
                continue
            cat, sub, layer, color, cut, pen = [v.strip() for v in line.split(",")]
            key = (cat.lower(), sub.lower())
            if not cat or key in rules or bool(cut) != bool(pen):
                raise ValueError(line)
            for name, aci in [(layer, color)] + ([(cut, pen)] if cut else []):
                if (not re.match(r"^[A-Z0-9_-]+$", name) or
                        not 1 <= int(aci) <= 255 or
                        colors.setdefault(name, int(aci)) != int(aci)):
                    raise ValueError(line)
            rules[key] = (layer, int(color), cut or layer, int(pen or color))
    return rules


def apply_rules(table, rules):
    mapped, skipped = [], []
    for key in list(table.GetKeys()):
        cat = (key.CategoryName or "").strip().lower()
        sub = (key.SubCategoryName or "").strip().lower()
        label = cat + "/" + sub
        rule = rules.get((cat, sub), rules.get((cat, "")))
        if not rule:
            skipped.append(label)
            continue
        info = table[key]
        info.LayerName, info.ColorNumber = rule[:2]
        if info.CutLayerName:
            info.CutLayerName, info.CutColorNumber = rule[2:]
        table[key] = info
        mapped.append(label + " -> " + rule[0] + " / " + (info.CutLayerName or "-"))
    return mapped, skipped
