
def concatenator(*words):
  sentence = ''
  for word in words:
    sentence += word + ' '
  last_ward = words[-1]
  return sentence.rstrip(), last_ward

def multiplier(num1, num2):
  return num1 * num2

def tax_calculator(subtotal, sales_tax=.06):
  tax = round(subtotal * sales_tax, 2)
  grand_total = round(subtotal + tax, 2)
  return [subtotal, tax, grand_total]