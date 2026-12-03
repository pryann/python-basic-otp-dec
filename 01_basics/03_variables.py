#  int:  immutable
age = 33
print(age)
print(id(age))

age = 30
print(age)
print(id(age))
# névadási szabályok:

# ne legyen foglalt  szó (keyword)
# print(help("keywords"))
# PascalCase, camelCase, kebab-case, snake_case
# TaxRate, taxRate, tax-rate, tax_rate
# a python  snake_case-t használ legtöbbször, de pl class az PascalCase
# tartalmazhat: a-z, A-Z, 0-9, _
# ne kezdődjön számmal
# kezdődhet _-al, de ez speciális jelentéssel bír
# const: default nincs, de mégis jelöljük, nagybetűs névadás
# SMTP_CONFIG = ....
