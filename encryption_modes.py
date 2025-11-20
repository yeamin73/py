#!/usr/bin/env python3 

import os
import time
import binascii
import subprocess

plaintext = "Sept_24!"
key = "3518a7fa4b7fff79de0ce375a579eec1"
iv = "a2e40ca82add7fff5323805f75388b75"

modes = ["ECB", "CBC", "CFB", "OFB"]

with open("plaintext.txt", "w") as f:
	f.write(plaintext)

def run_cmd_subrpocess(cmd):

	subprocess.run(["gnome-terminal", "-x", "bash", "-c", cmd],stderr=subprocess.STDOUT, stdout=subprocess.PIPE)


def file_check(file_path):

	while not os.path.isfile(file_path):
		time.sleep(1)

	with open(file_path, "rb") as f:
		content = f.read()
		
	print("File content is: {}".format(content))
		
	print("File HexDump is: {}".format(binascii.hexlify(content).decode("ascii")))
	


for mode in modes:

	encryption_cmd="openssl enc -aes-256-{} -e -in plaintext.txt -out ciphertext_{}.txt -k {} -iv {}".format(mode,mode,key,iv)

	print("------------{}------------".format(mode))

	run_cmd_subrpocess(encryption_cmd)
	
	print("Encrypted file contents:")
	file_check("ciphertext_{}.txt".format(mode))
	
	decryption_cmd="openssl enc -aes-256-{} -d -nopad -in ciphertext_{}.txt -out plaintext_{}.txt -k {} -iv {}".format(mode,mode,mode,key,iv)
	
	run_cmd_subrpocess(decryption_cmd)
	
	print("Decrypted file contents:")
	file_check("plaintext_{}.txt".format(mode))
	
