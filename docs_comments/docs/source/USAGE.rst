Usage
=====

Parse a sales record and calculate total::

    from sales import _row, total

    line = "coffee,drinks,5.0,3"
    record = _row(line)
    print(total([record]))  # 15.0

    # with discount
    print(total([record], 10))  # 13.5
