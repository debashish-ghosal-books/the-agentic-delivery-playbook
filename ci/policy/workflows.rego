# From The Agentic Delivery Playbook, Appendix F.4.
package main

import rego.v1

deny contains msg if {
	not input.permissions
	msg := "Set a top-level 'permissions' block. Start with contents: read."
}

deny contains msg if {
	input.permissions == "write-all"
	msg := "Don't use 'permissions: write-all'."
}

deny contains msg if {
	some scope, level in input.permissions
	level == "write"
	msg := sprintf("Grant '%s: write' to the job that needs it.", [scope])
}
