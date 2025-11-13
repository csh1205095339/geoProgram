import time

import requests
from redis import Redis
from redis.asyncio import Redis as asyRedis
common_redis4 = Redis(host="172.16.0.24", password="aiyingli@@123", db=4, decode_responses=True)
common_redis1 = Redis(host="172.16.0.24", password="aiyingli@@123", db=1, decode_responses=True)
common_redis2 = Redis(host="172.16.0.24", password="aiyingli@@123", db=2, decode_responses=True)

asy_redis4 = asyRedis(host="172.16.0.24", password="aiyingli@@123", db=4, decode_responses=True)
asy_redis1 = asyRedis(host="172.16.0.24", password="aiyingli@@123", db=1, decode_responses=True)
asy_redis2 = asyRedis(host="172.16.0.24", password="aiyingli@@123", db=2, decode_responses=True)






def get_proxy():
	while 1:
		proxy = common_redis2.srandmember("new_proxy_list_all")
		if proxy:
			return {"http": f"http://{proxy}", "https": f"http://{proxy}"}
		else:
			time.sleep(1)


def get_proxy_kuai():
	proxy = requests.get("https://kps.kdlapi.com/api/getkps/?secret_id=onzryloi6f5ss1crz5jb&signature=32utjemh681jhykr6u0lmixqyz1rvudk&num=1&sep=1").text
	if proxy:
		return {"http": f"http://{proxy}", "https": f"http://{proxy}"}
	else:
		time.sleep(1)


from kafka import KafkaProducer
import json
import random


def producer_message(topic, key, data_list):
	# Kafka 配置
	bootstrap_servers = ['172.16.3.6:9092']  # 替换为你的Kafka地址
	# topic = 'aidso_monitor'  # 目标主题

	# 创建生产者，优化批量发送参数
	producer = KafkaProducer(
		bootstrap_servers=bootstrap_servers,
		key_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode('utf-8'),
		value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode('utf-8'),
		# 批量发送优化参数
		batch_size=16384,
		linger_ms=5,
		compression_type='snappy'
	)

	try:
		for i in data_list:
			producer.send(topic, key=random.randint(0, key), value=i)
		producer.flush()
	except Exception as e:
		print(f"发送失败：{str(e)}")
