
import os
import sys
import nltk
from nltk.corpus import wordnet as wn

def demangle_synset_name(name):
    synset = ""
    if (len(name) < 3):
        return synset
    i = 0
    while (i < len(name)):
        n = name[i:(i+1)]
        if (n == "_"):
            next = ""
            j = i+1
            while (j < len(name)):
                x = name[j:(j+1)]
                next += x
                if (x == "_"):
                    break
                j += 1
            if (len(next) == 0):
                break
            if (next[0:1] == n):
                synset += n
            else:
                synset += chr(int(next[:(len(next)-1)]))
            i = j+1
            continue
        synset += n
        i += 1
    return synset[1:]

def mangle_synset_name(synset):
    name = ""
    for i in range(len(synset)):
        s = synset[i:(i+1)]
        if (s == "_"):
            name += "__"
            continue
        if not (s.isalnum()):
            name += "_"+str(ord(s))+"_"
            continue
        name += s
    """
    if (sys.flags.debug):
        print("\"%s\" (\"%s\") -> \"%s\""%tuple([demangle_synset_name("__"+name), synset, "__"+name]))
    """
    return "__"+name

def write_cxx_file(lines, path):
    success = True
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if (len(lines) > 0):
            descriptor = open(path, "w")
            for line in lines:
                descriptor.write(line+"\n")
            descriptor.close()
    except:
        success = False
    if ((success) and (sys.flags.debug)):
        print(path)
    return success

def generate_cxx_header_file(namespaces, synset, name, path, directory, hypernyms, hyponyms, member_holonyms, root_hypernyms, lemma_names):
    lines = []
    guard = "CXX_%s_HPP"%tuple([name.upper()])
    lines.append("#ifndef %s"%tuple([guard]))
    lines.append("#define %s"%tuple([guard]))
    lines.append("#include \"wn/Synsets.hpp\"")
    lines.append("#include \"wn/Synset.hpp\"")
    for namespace in namespaces:
        lines.append("namespace %s {"%tuple([namespace]))
    if (len(hypernyms) > 0):
        line = "\tclass %s : public virtual Synset"%tuple([name])
        for hypernym in hypernyms:
            mangling = mangle_synset_name(hypernym.name())
            line += ", public virtual "+mangling
        line += " {"
        lines.append(line)
    else:
        lines.append("\tclass %s : public virtual Synset {"%tuple([name]))
    lines.append("\t\tpublic:")
    lines.append("\t\t\t%s();"%tuple([name]))
    lines.append("\t\t\tvirtual ~%s();"%tuple([name]))
    if (len(hypernyms) > 0):
        lines.append("\t\t\tvirtual const Synset** hypernyms(void) const override;")
    if (len(hyponyms) > 0):
        lines.append("\t\t\tvirtual const Synset** hyponyms(void) const override;")
    if (len(member_holonyms) > 0):
        lines.append("\t\t\tvirtual const Synset** member_holonyms(void) const override;")
    if (len(root_hypernyms) > 0):
        lines.append("\t\t\tvirtual const Synset** root_hypernyms(void) const override;")
    if (len(lemma_names) > 0):
        lines.append("\t\t\tvirtual const char** lemma_names(void) const override;")
    lines.append("\t};")
    for namespace in namespaces:
        lines.append("}")
    lines.append("#endif")
    return write_cxx_file(lines, path)

def generate_cxx_source_file(namespaces, synset, name, path, directory, hypernyms, hyponyms, member_holonyms, root_hypernyms, lemma_names):
    lines = []
    prefix = ""
    for namespace in namespaces:
        prefix += namespace+"::"
    lines.append("#include \"wn/gen/%s.hpp\""%tuple([name]))
    if (len(hypernyms) > 0):
        lines.append("%s%s::%s() : Synset(\"%s\")"%tuple([prefix, name, name, synset.pos()]))
        for hypernym in hypernyms:
            lines.append("\t,"+prefix+mangle_synset_name(hypernym.name())+"()")
    else:
        lines.append("%s%s::%s() : Synset(\"%s\") {"%tuple([prefix, name, name, synset.pos()]))
    lines.append("}")
    lines.append("%s%s::~%s() {"%tuple([prefix, name, name]))
    lines.append("}")
    if (len(hypernyms) > 0):
        line = "\treturn {"
        for hypernym in hypernyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(hypernym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::hypernyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("}")
    if (len(hyponyms) > 0):
        line = "\treturn {"
        for hyponym in hyponyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(hyponym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::hyponyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("}")
    if (len(member_holonyms) > 0):
        line = "\treturn {"
        for member_holonym in member_holonyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(member_holonym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::member_holonyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("}")
    if (len(root_hypernyms) > 0):
        line = "\treturn {"
        for root_hypernym in root_hypernyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(root_hypernym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::root_hypernyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("}")
    if (len(lemma_names) > 0):
        line = "\treturn {"
        for lemma_name in lemma_names:
            line += "\"%s\", "%tuple([mangle_synset_name(lemma_name)])
        line += "nullptr};"
        lines.append("const char** %s%s::lemma_names(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("}")
    return write_cxx_file(lines, path)

def generate_cxx_class(namespaces, synset, name, directory, lemma_names):
    hypernyms = synset.hypernyms()
    hyponyms = synset.hyponyms()
    member_holonyms = synset.member_holonyms()
    root_hypernyms = synset.root_hypernyms()
    generate_cxx_header_file(namespaces, synset, name, os.path.join(directory, "include", "wn", "gen", name+".hpp"), directory, hypernyms, hyponyms, member_holonyms, root_hypernyms, lemma_names)
    generate_cxx_source_file(namespaces, synset, name, os.path.join(directory, "src", "wn", "gen", name+".cpp"), directory, hypernyms, hyponyms, member_holonyms, root_hypernyms, lemma_names)

try:
    synsets = wn.all_synsets()
except:
    nltk.download("wordnet")
index = 0
synsets = wn.all_synsets()
if (sys.flags.debug):
    synsets = list(synsets)
lines = []
headers = []
lines.append("#ifndef SYNSETS_HPP")
lines.append("#define SYNSETS_HPP")
lines.append("namespace wn {")
lines.append("\tclass Synsets {")
lines.append("\t\ttemplate <typename T> static T* synset() {")
lines.append("\t\t\tstatic T singleton;")
lines.append("\t\t\treturn &singleton;")
lines.append("\t\t}")
lines.append("\t};")
lines.append("}")
for synset in synsets:
    index += 1
    if (sys.flags.debug):
        print(str(index)+" / "+str(len(synsets)))
    name = mangle_synset_name(synset.name())
    lemma_names = [str(lemma.name()) for lemma in synset.lemmas()]
    generate_cxx_class(["wn"], synset, name, os.getcwd(), lemma_names)
    headers.append("#include \"wn/gen/%s.hpp\""%tuple([name]))
write_cxx_file(lines+headers+["#endif"], os.path.join(os.getcwd(), "include", "wn", "Synsets.hpp"))

