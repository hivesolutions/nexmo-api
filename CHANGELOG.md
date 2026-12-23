# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

*

### Changed

*

### Fixed

*

## [0.2.0] - 2026-12-23

### Added

* Sending of WhatsApp messages, from the templates approved by Meta or as a free answer to the customer, with an optional SMS for the customers that have no WhatsApp - [#2](https://github.com/hivesolutions/nexmo-api/pull/2)

### Changed

* SMS sent through the newer Messages API of Vonage, a refused one now raising an error with its reason - [#1](https://github.com/hivesolutions/nexmo-api/pull/1)
* Python 3.15 in the continuous integration pipeline
* Releases built on Python 3.15
* Line endings of the files normalized to LF
