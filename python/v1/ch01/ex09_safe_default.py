"""The usual fix: None as default, and a copy of what you keep."""


class IssueLog:
    def __init__(self, issues=None):
        if issues is None:
            self.issues = []
        else:
            self.issues = list(issues)   # own copy, any iterable

    def add(self, message):
        self.issues.append(message)


shared = ["Wall W1 has no storey"]
log = IssueLog(shared)
log.add("Door D1 below 900 mm")
print(shared)
print(log.issues)
print(IssueLog().issues is IssueLog().issues)
