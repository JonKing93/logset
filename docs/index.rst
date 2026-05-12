logset
======

.. image:: https://img.shields.io/badge/Python-3.11+-blue
    :alt: Python
    :target: https://www.python.org/downloads
.. image:: https://img.shields.io/pypi/v/logset.svg?color=green
    :alt: PyPI
    :target: https://pypi.org/project/logset
.. image:: https://github.com/JonKing93/logset/actions/workflows/build.yml/badge.svg?branch%3Amain
    :alt: Build Status
    :target: https://github.com/JonKing93/logset/actions/workflows/build.yml?query=branch%3Amain
.. image:: https://coveralls.io/repos/github/JonKing93/logset/badge.svg?branch=main
    :alt: Coverage
    :target: https://coveralls.io/github/JonKing93/logset?branch=main
.. image:: https://img.shields.io/badge/License-MIT-blue
    :alt: License
    :target: https://opensource.org/license/mit


Convenience functions for setting up console and file logs.

About
-----

Python's `logging`_ library is powerful, but comes with a steep learning curve and several common "gotchas". The logset library helps address this by providing convenience functions for setting up basic console (`sys.stderr`_) and file logs. Each function lets you configure a log at a given logging level using a single function call.

Critically, logset requires minimal familiarity with the logging library, so developers can simply focus on what their logs should do, without needing to manage complex logging objects. The commands also help prevent issues wherein (1) messages are not logged as expected, and (2) messages are duplicated in a logging target.


Examples
--------
Log messages to the console (`sys.stderr`_) at a given level::

    import logset

    logset.console.debug("my-logger")  # Logs at the DEBUG level
    logset.console.info("my-logger")   # Logs at the INFO level
    # Also includes functions for the "warning", "error", and "critical" levels

Log messages to file at a given level::

    logset.file.debug("my-logger", "my-file.log")
    logset.file.info("my-logger", "my-file.log")
    # Also includes functions for the "warning", "error", and "critical" levels

Customize the format of different logs::

    logset.console.info("my-logger", "%(message)s")
    logset.file.debug("my-logger", "my-file.log", "%(asctime)s - %(name)s - %(message)s)

Log to a file that rotates after reaching a maximum allowed size::

    # Rotates after reaching 1MB, saving backups of the 2 most recent rotated logs
    logset.file.info("my-logger", "my-file.log", rotate_bytes=1000000, backup_count=2)

Log to a file that rotates on a `fixed time interval <TimedRotatingFileHandler_>`_::

    # Rotates after 7 days, saving backups of the 2 previous logs
    logset.file.info(
        "my-logger", "my-file.log", rotate_when="D", rotate_interval=7, backup_count=2
    )

.. caution::

    Rotating on a fixed time interval is only supported for long-running processes. Consult the :ref:`user guide <timed rotation warning>` for more details.



Why use logset?
---------------

Action oriented
+++++++++++++++
The motivation for logset is to allow developers to focus on what their logs should *do*, without requiring familiarity with the complex `logging`_ ecosystem. For example, to implement an application that:

* Logs messages to the console at the info level, and
* Logs timestamped messages to a file at the debug level

you can use the simple and readable::

    logset.console.info("my-logger")
    logset.file.debug("my-logger", "my-file.log", format="%(asctime)s - %(message)s")

By contrast, implementing the same task with the `logging`_ library would require you to create a `Logger`_, `StreamHandler`_, `FileHandler`_, and two `Formatter`_ objects, and then configure the logger and handler logging levels to ensure the correct messages are emitted to the correct places.

Preventing common "gotchas"
+++++++++++++++++++++++++++
Another motivation for logset is to help prevent two common "gotchas" that can occur when working the with the `logging`_ library.

The first common issue occurs when a handler is attached to a `Logger`_ with a certain `logging level <levels_>`_, but then seemingly fails to emit messages because the associated Logger object is incorrectly set to a higher logging level. Logset addresses this by ensuring loggers are set to a logging level at least as low as any new handlers.

A second common issue occurs when a logger has multiple handlers logging to sys.stderr or to the same file. When this occurs, the console or file is filled with duplicated messages as multiple handlers emit the same message to the same place. Logset addresses this by removing handlers with duplicate targets whenever a new handler is added.


.. toctree::
    :caption: Usage
    :hidden:

    Introduction <self>
    Installation <usage/install>
    User Guide <usage/user-guide>
    API Reference <usage/api>

.. toctree::
    :caption: Resources
    :hidden:

    Contributing <project/contributing>
    Release Notes <project/release-notes>
    License <project/license>
    Github Repository <https://github.com/JonKing93/logset>
    PyPI <https://pypi.org/project/logset/>
