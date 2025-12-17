# libgen-dl

So LibGen finally got addy enough that I had a good enough excuse to build this. libgen-dl is a CLI run on Python, It uses the module `BeautifulSoup4` to scrape LibGen and present the results through a CLI.

## Requirements

The program has a couple of dependencies you can find them in the `requirements.txt` file.

## Usage

Set up the program and run

```
<path-to-python-exe> <path-to-main.py> --help
```

to get started. I will try to update the docs later on. If you know how to, go ahead and setup the program to be run as an executable.

If you dont know how, I'll try to update the project later - but for now, I've included a `cmd` file for your reference just set it up like that.

Once you have set it up like an executable, you can just run

```
libgen-dl --help
```

to get started.

> if the table turns out ugly zoom out in your cmd, it'll work.

## Future Updates

- Make the program easier to modify for those intrested, I built this in a rush so right now it looks kinda horrible.
- Update the docs a lot more so setup and usage should be easier.
- Try to include more features; right now libgen-dl is tailored for my usecase. If anyone is using this program and would like to see more features, do open an issue here.
