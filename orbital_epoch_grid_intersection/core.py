
def run(data):
    series=[]
    for side in ("reference","candidate"):
        values=data[side]
        if not isinstance(values,list) or len(values)>20000 or any(type(v) is not int for v in values) or any(b<=a for a,b in zip(values,values[1:])):
            raise ValueError("ordered ticks")
        series.append(set(values))
    a,b=series
    return dict(shared=len(a&b),reference_only=sorted(a-b),candidate_only=sorted(b-a))
