"""The same four findings, reported three weeks running."""

import uuid

from clinic_full import build
from findings import check
from register import topic_guid

found = check(build())
for f in found:
    print(f"{f.key.split('/')[0]:4}{f.title}")

random_ids, keyed_ids = {}, {}
for week in (1, 2, 3):
    for f in found:
        random_ids[str(uuid.uuid4())] = f.title
        keyed_ids[topic_guid(f.key)] = f.title
    print(
        f"week {week}: {len(random_ids):2} topics with a new id each"
        f" run, {len(keyed_ids)} with an id made from the key"
    )
print(topic_guid("M1/proxies"))
print(topic_guid("M1/proxies"))
