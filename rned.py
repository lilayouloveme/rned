import sys, os

class RNEd:
    def __init__(self, filename=None):
        self.lines = []
        self.filename = filename
        self.dirty = False
        if filename:
            self.load()

    def load(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                self.lines = f.read().splitlines()
        self.dirty = False

    def save(self):
        with open(self.filename, 'w') as f:
            f.write('\n'.join(self.lines) + '\n')
        self.dirty = False

    def run(self):
        while True:
            cmd = input('> ').strip()
            if cmd == 'q':
                if self.dirty:
                    print('?')
                else:
                    break
            elif cmd == 'w':
                if self.filename:
                    self.save()
                else:
                    print('No filename')
            elif cmd.startswith('w '):
                self.filename = cmd[2:]
                self.save()
            elif cmd == 'wq':
                if self.filename:
                    self.save()
                    break
                else:
                    print('No filename')
            elif cmd.isdigit():
                line = int(cmd) - 1
                if 0 <= line < len(self.lines):
                    print(self.lines[line])
            elif cmd == 'p':
                for line in self.lines:
                    print(line)
            elif cmd.startswith('a'):
                while (text := input('.')) != '.':
                    self.lines.append(text)
                self.dirty = True
            elif cmd.startswith('i '):
                line = int(cmd[2:]) - 1 if len(cmd) > 2 else len(self.lines) - 1
                while (text := input('.')) != '.':
                    self.lines.insert(line, text)
                    line += 1
                self.dirty = True
            elif cmd.startswith('d '):
                line = int(cmd[2:]) - 1
                if 0 <= line < len(self.lines):
                    del self.lines[line]
                    self.dirty = True
            else:
                print('?')

if __name__ == '__main__':
    filename = sys.argv[1] if len(sys.argv) > 1 else None
    editor = RNEd(filename)
    editor.run()
