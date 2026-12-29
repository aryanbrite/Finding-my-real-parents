# Distribution settings for the GUI kit preview.
init python:
    build.name = "harrypotterandthephiloophersstone"
    build.directory_name = "HarryPotterAndThePhiloophersStone-1.0"
    build.executable_name = "HarryPotterAndThePhiloophersStone"
    build.include_update = False
    build.classify("game/testcases.rpy", None)
    build.classify("game/testcases.rpyc", None)
    build.classify("game/saves/**", None)
    build.classify("game/cache/**", None)
    build.classify("qa/**", None)
    build.classify("tests/**", None)
    build.classify("tools/**", None)
    build.classify("log.txt", None)
    build.classify("errors.txt", None)
    build.classify("traceback.txt", None)
    build.documentation("*.md")
    build.documentation("*.txt")
