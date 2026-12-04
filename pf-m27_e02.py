def gross(net):
    """Return the gross amount for a net amount, including VAT."""
    # We assume the standard VAT rate of 23%, so gross = net * 1.23.
    return net * 1.23


print(gross(100))
