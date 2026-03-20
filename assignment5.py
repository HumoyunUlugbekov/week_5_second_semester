from abc import ABC, abstractmethod

class Filter(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def apply(self, value):
        pass

    def check(self, value):
        result = self.apply(value)
        status = "PASS" if result else "FAIL"
        print(f"[{status}] {self.name}: {value}")
        return result

class ExtensionFilter(Filter):
    def __init__(self, allowed):
        name = f"Extension({','.join(allowed)})"
        super().__init__(name)
        self.allowed = allowed

    def apply(self, value):
        result = False
        parts = value.split(".")
        if len(parts) > 1:
            ext = parts[-1]
            if ext in self.allowed:
                result = True
        return result

class MaxSizeFilter(Filter):
    def __init__(self, max_size):
        name = f"MaxSize({max_size})"
        super().__init__(name)
        self.max_size = max_size

    def apply(self, value):
        return  len(value) <= self.max_size

class NoSpacesFilter(Filter):
    def __init__(self):
        super().__init__("NoSpaces")
    def apply(self, value):    
        if " " in value:
              return False
        else:
              return True

class StartsWithLetterFilter:
    def __init__(self):
        self.name = "StartsWithLetter"
    def apply(self, value):
        result = False
        if len(value) > 0:
              first_char = value[0]
              if 'a' <= first_char <= 'z' or 'A' <= first_char <= 'Z':
                    result = True
        return result

    def check(self, value):
        result = self.apply(value)
        status = "PASS" if result else "FAIL"
        print(f"[{status}] {self.name}: {value}")
        return result

class UploadReport:
    def __init__(self):
        self.entries = []

    def add(self, filter_name, value, passed):
        result = (filter_name, value, passed)
        self.entries.append(result)

    def summary(self):
        total = len(self.entries)
        passed = sum(p for name, value, p in self.entries)
        failed = total - passed
        print(f"Total: {total}, Passed: {passed}, Failed: {failed}")

class UploadField:
    def __init__(self, field_name):
        self.field_name = field_name
        self.filters = []
        self.report = UploadReport()

    def add_filter(self, filter_obj):
        self.filters.append(filter_obj)

    def validate(self, value):
        print(f'Validating {self.field_name}: "{value}"')
        all_passed = True
        for f in self.filters:
            result = f.check(value)
            self.report.add(f.name, value, result)
            if not result:
                all_passed = False
        return all_passed

    def show_report(self):
        print(f"--- Report for {self.field_name} ---")
        self.report.summary()


upload = UploadField('avatar')
upload.add_filter(ExtensionFilter(['jpg', 'png', 'pdf']))
upload.add_filter(MaxSizeFilter(20))
upload.add_filter(NoSpacesFilter())
upload.add_filter(StartsWithLetterFilter())

valid1 = upload.validate('profile_pic.jpg')
print(f'Valid: {valid1}\n')

valid2 = upload.validate('my document.exe')
print(f'Valid: {valid2}\n')

valid3 = upload.validate('123.png')
print(f'Valid: {valid3}\n')

upload.show_report()

try:
    f = Filter('test')
except TypeError:
    print('Cannot instantiate abstract class')	
