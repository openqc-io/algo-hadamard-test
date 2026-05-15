"""Auto-generated template for hadamard-test.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// Hadamard test: estimate Re(<psi|U|psi>) for U=Z, |psi>=|+>\n// q[0]: ancilla, q[1]: system qubit |psi>\nqreg q[2];\ncreg c[1];\n// Prepare |psi> = |+>\nh q[1];\n// Hadamard test circuit\nh q[0];\ncz q[0],q[1];\nh q[0];\n// Measure ancilla: P(0) = (1 + Re(<psi|U|psi>)) / 2 = 0.5\nmeasure q[0] -> c[0];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
