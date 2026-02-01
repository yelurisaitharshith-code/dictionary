Python 3.6.7 (v3.6.7:6ec5cf24b7, Oct 20 2018, 13:35:33) [MSC v.1900 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #accessing a element
>>> a={"name":"sai","city":"vij"}
>>> a["name"]
'sai'
>>> a["city"]
'vij'
>>> #update
>>> a={"date":23,"day":"fri","time":10}
>>> a.update({"month":"jan"})
>>> a
{'date': 23, 'day': 'fri', 'time': 10, 'month': 'jan'}
>>> a.update({"month":"jan","min":2})
>>> a
{'date': 23, 'day': 'fri', 'time': 10, 'month': 'jan', 'min': 2}
>>> #set default
>>> a={"course":"python"}
>>> a.setdefault("institute","codegnan")
'codegnan'
>>> a
{'course': 'python', 'institute': 'codegnan'}
>>> #pop
>>> a={"food":"biryani","fruit":"mango"}
>>> a.pop("food")
'biryani'
>>> a
{'fruit': 'mango'}
>>> #popitem
>>> a.popitem()
('fruit', 'mango')
>>> a
{}
>>> #copy
>>> a={"name":"sai","mail":"yst@"}
>>> a.cpoy()
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a.cpoy()
AttributeError: 'dict' object has no attribute 'cpoy'
>>> a
{'name': 'sai', 'mail': 'yst@'}
>>> b=a.copy()
>>> b
{'name': 'sai', 'mail': 'yst@'}
>>> #len
>>> len(a)
2
>>> #count
>>> #clear
>>> a.clear()
>>> a
{}
>>> #get
>>> a={"year":2026,"month":"jan"}
>>> a.get("year")
2026
>>> 
>>> 
>>> a={"idno":[1,2,3,4],"name":["sai","yst","AKHIL"]}
>>> print(a)
{'idno': [1, 2, 3, 4], 'name': ['sai', 'yst', 'AKHIL']}
>>> type(a)
<class 'dict'>
>>> a.keys
<built-in method keys of dict object at 0x000001E354B3C090>
>>> a.keys()
dict_keys(['idno', 'name'])
>>> a.values()
dict_values([[1, 2, 3, 4], ['sai', 'yst', 'AKHIL']])
>>> 
