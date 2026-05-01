import hashlib
import uuid
# 生成hash值
def gen_hash(text):
    return hashlib.md5(text.encode('utf-8')).hexdigest()

# 生成uuid
def get_uuid():
    return uuid.uuid4().hex

def stream_print(iter):
    for chunk in iter:
        print(chunk, end="")

if __name__ == '__main__':
    print(gen_hash("12345"))