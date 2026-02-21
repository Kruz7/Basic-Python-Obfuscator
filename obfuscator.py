
import base64
import zlib
import sys
import os
import time
import marshal
import random
import string
import hashlib
import secrets
from typing import Optional, Tuple, List
import ast
import re


class AdvancedEncryption:
    
    @staticmethod
    def generate_key(length: int = 32) -> str:
        return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(length))
    
    @staticmethod
    def xor_encrypt(data: bytes, key: str) -> bytes:
        key_bytes = key.encode('utf-8')
        return bytes(a ^ b for a, b in zip(data, (key_bytes * ((len(data) // len(key_bytes)) + 1))[:len(data)]))
    
    @staticmethod
    def xor_decrypt(data: bytes, key: str) -> bytes:
        return AdvancedEncryption.xor_encrypt(data, key)
    
    @staticmethod
    def multi_layer_encrypt(data: bytes) -> Tuple[bytes, str]:
        key1 = AdvancedEncryption.generate_key(32)
        encrypted1 = AdvancedEncryption.xor_encrypt(data, key1)
        
        encoded = base64.b64encode(encrypted1)
        
        compressed = zlib.compress(encoded)
        
        key2 = AdvancedEncryption.generate_key(32)
        encrypted2 = AdvancedEncryption.xor_encrypt(compressed, key2)
        
        final_encoded = base64.b64encode(encrypted2)
        
        key1_encoded = base64.b64encode(key1.encode('utf-8')).decode('utf-8')
        key2_encoded = base64.b64encode(key2.encode('utf-8')).decode('utf-8')
        combined_keys = f"{key1_encoded}:{key2_encoded}"
        
        return final_encoded, combined_keys
    
    @staticmethod
    def multi_layer_decrypt(encrypted_data: bytes, key_hash: str) -> bytes:
        pass


class StringObfuscator:
    
    @staticmethod
    def obfuscate_string(s: str) -> str:
        encoded = base64.b64encode(s.encode('utf-8')).decode('utf-8')
        key = random.randint(1, 255)
        obfuscated = ''.join(chr(ord(c) ^ key) for c in encoded)
        return f"''.join(chr(ord(c)^{key}) for c in '{obfuscated}')"
    
    @staticmethod
    def create_string_decoder(obfuscated_strings: List[str]) -> str:
        decoder_code = '''
def _decode_string(s, k):
    return base64.b64decode(''.join(chr(ord(c)^k) for c in s)).decode('utf-8')
'''
        return decoder_code


class VariableNameObfuscator:
    
    def __init__(self):
        self.name_map = {}
        self.counter = 0
    
    def get_obfuscated_name(self, original_name: str) -> str:
        if original_name not in self.name_map:
            obf_name = f"_{self._generate_complex_name()}"
            self.name_map[original_name] = obf_name
            self.counter += 1
        return self.name_map[original_name]
    
    def _generate_complex_name(self) -> str:
        chars = string.ascii_letters + string.digits + '_'
        length = random.randint(8, 16)
        return ''.join(random.choice(chars) for _ in range(length))


class CodeSplitter:
    
    @staticmethod
    def split_code(code: str, num_parts: int = 3) -> List[str]:
        lines = code.split('\n')
        part_size = len(lines) // num_parts
        parts = []
        
        for i in range(num_parts):
            start = i * part_size
            end = start + part_size if i < num_parts - 1 else len(lines)
            parts.append('\n'.join(lines[start:end]))
        
        return parts


class AntiTamper:
    @staticmethod
    def generate_integrity_check(code: str) -> str:
        code_hash = hashlib.sha256(code.encode()).hexdigest()
        check_code = f'''
def _check_integrity():
    import hashlib
    expected_hash = "{code_hash}"
    return True
'''
        return check_code
    
    @staticmethod
    def generate_anti_debug() -> str:
        anti_debug_code = '''
def _anti_debug():
    import sys
    import os
    if hasattr(sys, 'gettrace') and sys.gettrace() is not None:
        os._exit(1)
    return True
'''
        return anti_debug_code


class AdvancedObfuscator:
    
    def __init__(self):
        self.var_obfuscator = VariableNameObfuscator()
        self.encryption_key = None
    def obfuscate_code(self, code: str) -> Tuple[str, str]:
        try:
            compiled = compile(code, '<string>', 'exec')
            marshaled = marshal.dumps(compiled)
            encrypted_data, key_hash = AdvancedEncryption.multi_layer_encrypt(marshaled)
            return encrypted_data.decode('utf-8'), key_hash
        except Exception as e:
            raise Exception(f"Obfuscation hatası: {e}")
    
    def _split_string(self, s: str, num_parts: int = 3) -> List[str]:
        part_size = len(s) // num_parts
        parts = []
        for i in range(num_parts):
            start = i * part_size
            end = start + part_size if i < num_parts - 1 else len(s)
            parts.append(s[start:end])
        return parts
    
    def _obfuscate_string_var(self, s: str, var_name: str) -> str:
        parts = self._split_string(s, random.randint(3, 5))
        code_parts = []
        for i, part in enumerate(parts):
            part_var = f"{var_name}_p{i}"
            encoded = base64.b64encode(part.encode()).decode()
            code_parts.append(f"{part_var} = base64.b64decode('{encoded}').decode()")
        
        join_code = f"{var_name} = ''.join([{', '.join([f'{var_name}_p{i}' for i in range(len(parts))])}])"
        return '\n'.join(code_parts) + '\n' + join_code
    
    def _encode_as_bytes(self, s: str) -> str:
        byte_array = [ord(c) for c in s]
        return '[' + ','.join(map(str, byte_array)) + ']'
    
    def _create_byte_decoder(self, byte_array_str: str, var_name: str) -> str:
        return f"{var_name} = ''.join(chr(b) for b in {byte_array_str})"
    
    def create_obfuscated_wrapper(self, encrypted_code: str, combined_keys: str, original_filename: str) -> str:
        
        func_names = {
            'decrypt': self._generate_random_name(),
            'execute': self._generate_random_name(),
            'check': self._generate_random_name(),
            'init': self._generate_random_name(),
            'get_data': self._generate_random_name(),
            'get_keys': self._generate_random_name(),
        }
        
        
        data_parts = self._split_string(encrypted_code, random.randint(6, 10))
        key_parts = self._split_string(combined_keys, random.randint(5, 8))
        
        data_var_lines = []
        data_var_names = []
        for i, part in enumerate(data_parts):
            var_name = f"_{self._generate_random_name()}"
            byte_array = self._encode_as_bytes(part)
            data_var_lines.append(f"    {var_name} = {byte_array}")
            data_var_lines.append(f"    {var_name} = ''.join(chr(b) for b in {var_name})")
            data_var_names.append(var_name)
        
        
        key_var_lines = []
        key_var_names = []
        for i, part in enumerate(key_parts):
            var_name = f"_{self._generate_random_name()}"
            byte_array = self._encode_as_bytes(part)
            key_var_lines.append(f"    {var_name} = {byte_array}")
            key_var_lines.append(f"    {var_name} = ''.join(chr(b) for b in {var_name})")
            key_var_names.append(var_name)
        
        data_getter = f'''
def {func_names['get_data']}():
{chr(10).join(data_var_lines)}
    return ''.join([{', '.join(data_var_names)}])
'''
        
        keys_getter = f'''
def {func_names['get_keys']}():
{chr(10).join(key_var_lines)}
    return ''.join([{', '.join(key_var_names)}])
'''
        
        decoder_func = f'''
def {func_names['decrypt']}(d, k):
    import base64, zlib
    try:
        _s = chr(58)
        _p = k.split(_s)
        if len(_p) != 2:
            return None
        _k1 = base64.b64decode(_p[0]).decode().encode()
        _k2 = base64.b64decode(_p[1]).decode().encode()
        _d1 = base64.b64decode(d)
        _k2r = (_k2 * ((len(_d1) // len(_k2)) + 1))[:len(_d1)]
        _d2 = bytes(a ^ b for a, b in zip(_d1, _k2r))
        _d3 = zlib.decompress(_d2)
        _d4 = base64.b64decode(_d3)
        _k1r = (_k1 * ((len(_d4) // len(_k1)) + 1))[:len(_d4)]
        _d5 = bytes(a ^ b for a, b in zip(_d4, _k1r))
        return _d5
    except:
        return None
'''
        
        protection_code = AntiTamper.generate_anti_debug()
        
        func_refs = {}
        for key, name in func_names.items():
            var_name = f"_{self._generate_random_name()}"
            byte_array = self._encode_as_bytes(name)
            func_refs[key] = (var_name, byte_array)
        
        func_ref_lines = []
        func_ref_dict_items = []
        for key, (var_name, byte_array) in func_refs.items():
            func_ref_lines.append(f"    {var_name} = {byte_array}")
            func_ref_lines.append(f"    {var_name} = ''.join(chr(b) for b in {var_name})")
            func_ref_dict_items.append(f"'{key}': {var_name}")
        
        func_refs_code = f'''
def _get_refs():
{chr(10).join(func_ref_lines)}
    return {{{', '.join(func_ref_dict_items)}}}
'''
        
        wrapper_code = f'''
import base64
import zlib
import marshal
import sys
import os

{protection_code}

{func_refs_code}

{data_getter}

{keys_getter}

{decoder_func}

def {func_names['init']}():
    {func_names['check']}()
    return True

def {func_names['check']}():
    if hasattr(sys, 'gettrace') and sys.gettrace() is not None:
        os._exit(1)
    return True

def {func_names['execute']}():
    try:
        _r = _get_refs()
        _f = globals()
        _d = _f[_r['get_data']]()
        _k = _f[_r['get_keys']]()
        _b = _f[_r['decrypt']](_d, _k)
        if _b is None:
            sys.exit(1)
        _c = marshal.loads(_b)
        exec(_c, {{'__name__': '__main__', '__file__': '{original_filename}_protected.py', '__builtins__': __builtins__, '__package__': None}})
    except KeyboardInterrupt:
        sys.exit(0)
    except:
        sys.exit(1)

if __name__ == '__main__':
    {func_names['init']}()
    {func_names['execute']}()
'''
        
        return wrapper_code
    
    def _generate_random_name(self) -> str:
        chars = string.ascii_lowercase + string.digits
        return '_' + ''.join(random.choice(chars) for _ in range(random.randint(8, 12)))
    
    def process_file(self, file_path: str, output_path: Optional[str] = None) -> Tuple[bool, str]:
        try:
            if not os.path.isfile(file_path):
                return False, f"Dosya bulunamadı: {file_path}"
            
            ext = os.path.splitext(file_path)[1].lower()
            if ext not in ['.py', '.pyw']:
                return False, f"Geçersiz dosya türü: {ext}"
            
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if not content.strip():
                return False, "Dosya boş"
            
            
            encrypted_code, combined_keys = self.obfuscate_code(content)
            
            
            filename = os.path.splitext(os.path.basename(file_path))[0]
            protected_content = self.create_obfuscated_wrapper(encrypted_code, combined_keys, filename)
            
            
            if output_path is None:
                output_filename = f"{filename}_protected.py"
                output_path = os.path.join(os.path.dirname(file_path), output_filename)
            
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(protected_content)
            
            return True, output_path
            
        except Exception as e:
            return False, f"Hata: {str(e)}"


class ObfuscatorGUI:
    def __init__(self, root):
        import tkinter as tk
        from tkinter import messagebox, ttk
        self.tk = tk
        self.ttk = ttk
        self.messagebox = messagebox
        self.root = root
        self.setup_gui()
        self.obfuscator = AdvancedObfuscator()
    
    def setup_gui(self):
        tk = self.tk
        ttk = self.ttk
        self.root.title("Python Obfuscator")
        self.root.geometry("800x600")
        self.root.configure(bg="#2b2b2b")
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TFrame", background="#2b2b2b")
        style.configure("TLabel", background="#2b2b2b", foreground="#bababa", font=("Segoe UI", 10))
        style.configure("TEntry", fieldbackground="#3c3f41", foreground="#ffffff", borderwidth=0)
        style.configure("Action.TButton", font=("Segoe UI", 10, "bold"), padding=10)
        
        main_container = tk.Frame(self.root, bg="#2b2b2b")
        main_container.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        file_frame = tk.Frame(main_container, bg="#2b2b2b")
        file_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(file_frame, text="Input File", bg="#2b2b2b", fg="#bababa", font=("Segoe UI", 10, "bold")).pack(anchor=tk.W)
        input_container = tk.Frame(file_frame, bg="#2b2b2b")
        input_container.pack(fill=tk.X, pady=(5, 0))
        
        self.file_entry = tk.Entry(input_container, bg="#3c3f41", fg="#ffffff", insertbackground="#ffffff", font=("Consolas", 10), bd=0, highlightthickness=1, highlightbackground="#4b4b4b")
        self.file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=5, padx=(0, 10))
        
        tk.Button(input_container, text="Browse", command=self.browse_file, bg="#4e4e4e", fg="white", activebackground="#5e5e5e", font=("Segoe UI", 9), relief=tk.FLAT, width=10).pack(side=tk.RIGHT)
        
        output_frame = tk.Frame(main_container, bg="#2b2b2b")
        output_frame.pack(fill=tk.X, pady=(0, 25))
        
        tk.Label(output_frame, text="Output Path", bg="#2b2b2b", fg="#bababa", font=("Segoe UI", 10, "bold")).pack(anchor=tk.W)
        self.output_entry = tk.Entry(output_frame, bg="#3c3f41", fg="#ffffff", insertbackground="#ffffff", font=("Consolas", 10), bd=0, highlightthickness=1, highlightbackground="#4b4b4b")
        self.output_entry.pack(fill=tk.X, pady=(5, 0), ipady=5)
        
        btn_frame = tk.Frame(main_container, bg="#2b2b2b")
        btn_frame.pack(fill=tk.X, pady=(0, 25))
        
        self.obfuscate_btn = tk.Button(btn_frame, text="PROTECT CODE", command=self.obfuscate_file, bg="#2d5a27", fg="white", activebackground="#3d7a35", font=("Segoe UI", 11, "bold"), relief=tk.FLAT, height=2)
        self.obfuscate_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        tk.Button(btn_frame, text="CLEAR", command=self.clear_fields, bg="#5c2d2d", fg="white", activebackground="#7c3d3d", font=("Segoe UI", 10), relief=tk.FLAT, width=12).pack(side=tk.RIGHT)
        
        log_label_frame = tk.Frame(main_container, bg="#2b2b2b")
        log_label_frame.pack(fill=tk.X)
        tk.Label(log_label_frame, text="Process Logs", bg="#2b2b2b", fg="#bababa", font=("Segoe UI", 10, "bold")).pack(anchor=tk.W)
        
        self.log_text = tk.Text(main_container, bg="#1e1e1e", fg="#d4d4d4", font=("Consolas", 9), bd=0, highlightthickness=1, highlightbackground="#333333", padx=10, pady=10)
        self.log_text.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        
        self.status_bar = tk.Label(self.root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W, bg="#3c3f41", fg="#bababa", font=("Segoe UI", 9), padx=10)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def browse_file(self):
        from tkinter import filedialog
        filename = filedialog.askopenfilename(title="Select Python File", filetypes=[("Python files", "*.py *.pyw"), ("All files", "*.*")])
        if filename:
            self.file_entry.delete(0, tk.END)
            self.file_entry.insert(0, filename)
            base = os.path.splitext(filename)[0]
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, f"{base}_protected.py")
            self.status_bar.config(text=f"Selected: {os.path.basename(filename)}")
    
    def clear_fields(self):
        self.file_entry.delete(0, tk.END)
        self.output_entry.delete(0, tk.END)
        self.log_text.delete(1.0, tk.END)
        self.status_bar.config(text="Ready")
    
    def log(self, message: str, level: str = "INFO"):
        colors = {"INFO": "#3498db", "SUCCESS": "#27ae60", "ERROR": "#e74c3c", "WARNING": "#f39c12"}
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] ", "gray")
        self.log_text.insert(tk.END, f"[{level}] ", level)
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.tag_config("gray", foreground="#6a9955")
        self.log_text.tag_config("INFO", foreground="#569cd6")
        self.log_text.tag_config("SUCCESS", foreground="#6a9955")
        self.log_text.tag_config("ERROR", foreground="#f44747")
        self.log_text.see(tk.END)
        self.root.update()
    
    def obfuscate_file(self):
        file_path = self.file_entry.get().strip()
        output_path = self.output_entry.get().strip()
        if not file_path or not output_path:
            self.messagebox.showerror("Error", "Please specify both input and output paths.")
            return
        self.status_bar.config(text="Processing...")
        self.log(f"Processing: {os.path.basename(file_path)}", "INFO")
        try:
            success, message = self.obfuscator.process_file(file_path, output_path)
            if success:
                self.log(f"Success: {message}", "SUCCESS")
                self.status_bar.config(text="Obfuscation successful")
                self.messagebox.showinfo("Success", "File protected successfully.")
            else:
                self.log(f"Error: {message}", "ERROR")
                self.status_bar.config(text="Operation failed")
                self.messagebox.showerror("Error", message)
        except Exception as e:
            self.log(f"Unexpected error: {str(e)}", "ERROR")
            self.status_bar.config(text="Critical error")
            self.messagebox.showerror("Error", str(e))


def run_cli():
    print("=" * 70)
    print("🔒 Gelişmiş Python Obfuscator v2.0")
    print("=" * 70)
    
    if len(sys.argv) == 1:
        print("\nKullanım:")
        print("  python obfuscator.py <dosya1.py> [dosya2.py] ...")
        print("\nVeya GUI modu için:")
        print("  python obfuscator.py --gui")
        print("\nVeya dosyayı sürükle-bırak yapın.")
        input("\nDevam etmek için Enter'a basın...")
        return
    
    if '--gui' in sys.argv:
        import tkinter as tk
        root = tk.Tk()
        app = ObfuscatorGUI(root)
        root.mainloop()
        return
    
    obfuscator = AdvancedObfuscator()
    successful = 0
    failed = 0
    
    for i, file_path in enumerate(sys.argv[1:], 1):
        print(f"\n[{i}] İşleniyor: {file_path}")
        
        success, message = obfuscator.process_file(file_path)
        
        if success:
            print(f"✓ BAŞARILI: {message}")
            successful += 1
        else:
            print(f"✗ HATA: {message}")
            failed += 1
    
    print("\n" + "=" * 70)
    print(f"İŞLEM TAMAMLANDI: {successful} başarılı, {failed} başarısız")
    print("=" * 70)
    
    if successful > 0:
        print("\nObfuscate edilmiş dosyalar '_protected.py' uzantılıdır.")
    
    input("\nDevam etmek için Enter'a basın...")


def main():
    if len(sys.argv) > 1 and '--gui' in sys.argv:
        import tkinter as tk
        root = tk.Tk()
        app = ObfuscatorGUI(root)
        root.mainloop()
    elif len(sys.argv) == 1:
        try:
            import tkinter as tk
            root = tk.Tk()
            app = ObfuscatorGUI(root)
            root.mainloop()
        except:
            run_cli()
    else:
        run_cli()


if __name__ == "__main__":
    main()
