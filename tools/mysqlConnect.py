#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pymysql
import os, sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)


class MYSQL_CONNECT:
	def __init__(self):
		## 连接mysql
		self.conn = pymysql.connect(host="tenant-2101894307-cn-beijing-public.bytehouse.volces.com", user="bytehouse", password="m1wUyPHX0H:JQDqesXaoc", port=3306,
									charset='utf8mb4', use_unicode=True)

		self.cursor = self.conn.cursor()
		# self.cursor.execute("USE {}".format(sql_db))  # 连接数据库
		print('***MySQL连接成功！***')
		self.lock = pymysql

	def _drain_cursor(self, cur):

		"""把游标上可能残留的结果集排空，避免 Command Out of Sync。"""
		try:
			_ = cur.fetchall()
		except Exception:
			pass
		while True:
			try:
				if not cur.nextset():
					break
				_ = cur.fetchall()
			except Exception:
				break

	def select_sql(self, select_sql):
		self.conn.ping(reconnect=True)
		self.cursor.execute(select_sql)
		data_list = self.cursor.fetchall()
		if data_list:
			print(f'查询成功已经返回{len(data_list)}条数据')
			return data_list
		else:
			# print('未查询到数据')
			return []

	def insert_sql(self, table, item_list, batch_size=1000):
		self.conn.ping(reconnect=True)
		keys = ', '.join(item_list[0].keys())
		values = ', '.join(['%s'] * len(item_list[0]))
		sql = 'INSERT INTO {}({}) VALUES ({})'.format(table, keys, values)
		try:
			for i in range(0, len(item_list), batch_size):
				batch_data = item_list[i:i + batch_size]
				batch_values = [tuple(item.values()) for item in batch_data]
				self.cursor.executemany(sql, batch_values)
				print('*** 成功写入{}条数据到MySQL！***'.format(len(batch_data)))
		except Exception as e:
			print(e)
			self.conn.rollback()
			if '1062' not in str(e):
				print(e)

	def update_sql(self, update_sql):
		self.conn.ping(reconnect=True)
		self.cursor.execute(update_sql)
		self.conn.commit()
		print('修改操作成功')

	def delete_sql(self, delete_sql):
		self.conn.ping(reconnect=True)
		self.cursor.execute(delete_sql)
		self.conn.commit()
		print('删除成功')

	def close_sql(self):
		self.conn.ping(reconnect=True)
		self.cursor.close()
		self.conn.close()

	def verify_data(self, select_data):
		self.conn.ping(reconnect=True)
		# 读取数据：
		self.cursor.execute(select_data)
		data_list = self.cursor.fetchall()
		if data_list:
			for data in data_list:
				if data[0]:
					return data[0]
				else:
					return 0
		else:
			return 0
