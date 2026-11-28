"""try, except, else and finally: which blocks run, and when."""


def read_width(pset):
    try:
        width = pset["Width"]
    except KeyError:
        print("  except: no Width")
        return None
    else:
        print("  else: found", width)
        return width
    finally:
        print("  finally: always runs")


print("first call")
print("result:", read_width({"Width": 900}))
print("second call")
print("result:", read_width({}))
