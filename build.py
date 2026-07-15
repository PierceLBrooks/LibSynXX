
import os
import sys
import json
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

def generate_cxx_header_file(index, namespaces, synsets, synset, names, name, path, directory, hypernyms, hyponyms, instance_hypernyms, instance_hyponyms, member_holonyms, part_holonyms, substance_holonyms, member_meronyms, part_meronyms, substance_meronyms, root_hypernyms, lemma_names, antonyms, domains):
    exclusions = []
    lines = []
    guard = "CXX_%s_HPP"%tuple([name.upper()])
    lines.append("#ifndef %s"%tuple([guard]))
    lines.append("#define %s"%tuple([guard]))
    lines.append("#include \"wn/Synsets.hpp\"")
    lines.append("#include \"wn/Synset.hpp\"")
    if (len(hypernyms) > 0):
        line = "\tclass %s : public virtual Synset"%tuple([name])
        for hypernym in hypernyms:
            mangling = mangle_synset_name(hypernym.name())
            line += ", public virtual "+mangling
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
                continue
            lines.append("#include \"wn/gen/%s.hpp\""%tuple([mangling]))
        line += " {"
        for namespace in namespaces:
            lines.append("namespace %s {"%tuple([namespace]))
        lines.append(line)
    else:
        for namespace in namespaces:
            lines.append("namespace %s {"%tuple([namespace]))
        lines.append("\tclass %s : public virtual Synset {"%tuple([name]))
    lines.append("\t\tpublic:")
    lines.append("\t\t\t%s();"%tuple([name]))
    lines.append("\t\t\tvirtual ~%s();"%tuple([name]))
    #if (len(antonyms) > 0):
    lines.append("\t\t\tvirtual const Synset** antonyms(void) const override;")
    #if (len(hypernyms) > 0):
    lines.append("\t\t\tvirtual const Synset** hypernyms(void) const override;")
    #if (len(hyponyms) > 0):
    lines.append("\t\t\tvirtual const Synset** hyponyms(void) const override;")
    #if (len(instance_hypernyms) > 0):
    lines.append("\t\t\tvirtual const Synset** instance_hypernyms(void) const override;")
    #if (len(instance_hyponyms) > 0):
    lines.append("\t\t\tvirtual const Synset** instance_hyponyms(void) const override;")
    #if (len(member_holonyms) > 0):
    lines.append("\t\t\tvirtual const Synset** member_holonyms(void) const override;")
    #if (len(part_holonyms) > 0):
    lines.append("\t\t\tvirtual const Synset** part_holonyms(void) const override;")
    #if (len(substance_holonyms) > 0):
    lines.append("\t\t\tvirtual const Synset** substance_holonyms(void) const override;")
    #if (len(member_meronyms) > 0):
    lines.append("\t\t\tvirtual const Synset** member_meronyms(void) const override;")
    #if (len(part_meronyms) > 0):
    lines.append("\t\t\tvirtual const Synset** part_meronyms(void) const override;")
    #if (len(substance_meronyms) > 0):
    lines.append("\t\t\tvirtual const Synset** substance_meronyms(void) const override;")
    #if (len(root_hypernyms) > 0):
    lines.append("\t\t\tvirtual const Synset** root_hypernyms(void) const override;")
    #if (len(lemma_names) > 0):
    lines.append("\t\t\tvirtual const char** lemma_names(void) const override;")
    #if (len(domains) > 0):
    lines.append("\t\t\tvirtual const char** domains(void) const override;")
    lines.append("\t};")
    for namespace in namespaces:
        lines.append("}")
    lines.append("#endif")
    if not (write_cxx_file(lines, path)):
        return None
    return exclusions

def generate_cxx_source_file(index, namespaces, synsets, synset, names, name, path, directory, hypernyms, hyponyms, instance_hypernyms, instance_hyponyms, member_holonyms, part_holonyms, substance_holonyms, member_meronyms, part_meronyms, substance_meronyms, root_hypernyms, lemma_names, antonyms, domains):
    exclusions = []
    lines = []
    prefix = ""
    for namespace in namespaces:
        prefix += namespace+"::"
    inclusions = []
    inclusions.append(name)
    if (len(antonyms) > 0):
        for antonym in antonyms:
            mangling = mangle_synset_name(antonym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    '''
    if (len(hypernyms) > 0):
        for hypernym in hypernyms:
            mangling = mangle_synset_name(hypernym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    '''
    if (len(hyponyms) > 0):
        for hyponym in hyponyms:
            mangling = mangle_synset_name(hyponym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(instance_hypernyms) > 0):
        for instance_hypernym in instance_hypernyms:
            mangling = mangle_synset_name(instance_hypernym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(instance_hyponyms) > 0):
        for instance_hyponym in instance_hyponyms:
            mangling = mangle_synset_name(instance_hyponym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(member_holonyms) > 0):
        for member_holonym in member_holonyms:
            mangling = mangle_synset_name(member_holonym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(part_holonyms) > 0):
        for part_holonym in part_holonyms:
            mangling = mangle_synset_name(part_holonym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(substance_holonyms) > 0):
        for substance_holonym in substance_holonyms:
            mangling = mangle_synset_name(substance_holonym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(member_meronyms) > 0):
        for member_meronym in member_meronyms:
            mangling = mangle_synset_name(member_meronym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(part_meronyms) > 0):
        for part_meronym in part_meronyms:
            mangling = mangle_synset_name(part_meronym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(substance_meronyms) > 0):
        for substance_meronym in substance_meronyms:
            mangling = mangle_synset_name(substance_meronym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    if (len(root_hypernyms) > 0):
        for root_hypernym in root_hypernyms:
            mangling = mangle_synset_name(root_hypernym.name())
            #"""
            if ((len(names) > 0) and not (mangling in names)):
                exclusions.append(mangling)
            #"""
            if not (mangling in inclusions):
                inclusions.append(mangling)
    for inclusion in inclusions:
        if (inclusion in exclusions):
            continue
        lines.append("#include \"wn/gen/%s.hpp\""%tuple([inclusion]))
    if (len(hypernyms) > 0):
        lines.append("%s%s::%s() : Synset(\"%s\", \"%s\")"%tuple([prefix, name, name, synset.name(), synset.pos()]))
        for hypernym in hypernyms:
            lines.append("\t,"+prefix+mangle_synset_name(hypernym.name())+"()")
        lines.append("\t{")
    else:
        lines.append("%s%s::%s() : Synset(\"%s\", \"%s\") {"%tuple([prefix, name, name, synset.name(), synset.pos()]))
    lines.append("}")
    lines.append("%s%s::~%s() {"%tuple([prefix, name, name]))
    lines.append("}")
    if (len(antonyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for antonym in antonyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(antonym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::antonyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::antonyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(hypernyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for hypernym in hypernyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(hypernym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::hypernyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::hypernyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(hyponyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for hyponym in hyponyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(hyponym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::hyponyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::hyponyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(instance_hypernyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for instance_hypernym in instance_hypernyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(instance_hypernym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::instance_hypernyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::instance_hypernyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(instance_hyponyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for instance_hyponym in instance_hyponyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(instance_hyponym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::instance_hyponyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::instance_hyponyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(member_holonyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for member_holonym in member_holonyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(member_holonym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::member_holonyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::member_holonyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(part_holonyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for part_holonym in part_holonyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(part_holonym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::part_holonyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::part_holonyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(substance_holonyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for substance_holonym in substance_holonyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(substance_holonym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::substance_holonyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::substance_holonyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(member_meronyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for member_meronym in member_meronyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(member_meronym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::member_meronyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::member_meronyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(part_meronyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for part_meronym in part_meronyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(part_meronym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::part_meronyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::part_meronyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(substance_meronyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for substance_meronym in substance_meronyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(substance_meronym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::substance_meronyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::substance_meronyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(root_hypernyms) > 0):
        line = "\tstatic const Synset* synsets[] = {"
        for root_hypernym in root_hypernyms:
            line += "Synsets::synset<%s>(), "%tuple([mangle_synset_name(root_hypernym.name())])
        line += "nullptr};"
        lines.append("const wn::Synset** %s%s::root_hypernyms(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn synsets;")
        lines.append("}")
    else:
        lines.append("const wn::Synset** %s%s::root_hypernyms(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(lemma_names) > 0):
        line = "\tstatic const char* lemmas[] = {"
        for lemma_name in lemma_names:
            line += "\"%s\", "%tuple([lemma_name.encode("unicode-escape").decode("utf-8")])
        line += "nullptr};"
        lines.append("const char** %s%s::lemma_names(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn lemmas;")
        lines.append("}")
    else:
        lines.append("const char** %s%s::lemma_names(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if (len(domains) > 0):
        line = "\tstatic const char* domain[] = {"
        for domain in domains:
            line += "\"%s\", "%tuple([domain.encode("unicode-escape").decode("utf-8")])
        line += "nullptr};"
        lines.append("const char** %s%s::domains(void) const {"%tuple([prefix, name]))
        lines.append(line)
        lines.append("\treturn domain;")
        lines.append("}")
    else:
        lines.append("const char** %s%s::domains(void) const {"%tuple([prefix, name]))
        lines.append("\treturn nullptr;")
        lines.append("}")
    if not (write_cxx_file(lines, path)):
        return None
    return exclusions

def generate_cxx_class(index, namespaces, synsets, synset, names, name, directory, lemma_names, antonyms, domains):
    hypernyms = synset.hypernyms()
    hyponyms = synset.hyponyms()
    instance_hypernyms = synset.instance_hypernyms()
    instance_hyponyms = synset.instance_hyponyms()
    member_holonyms = synset.member_holonyms()
    part_holonyms = synset.part_holonyms()
    substance_holonyms = synset.substance_holonyms()
    member_meronyms = synset.member_meronyms()
    part_meronyms = synset.part_meronyms()
    substance_meronyms = synset.substance_meronyms()
    root_hypernyms = synset.root_hypernyms()
    exclusions = generate_cxx_source_file(index, namespaces, synsets, synset, names, name, os.path.join(directory, "src", "wn", "gen", name+".cpp"), directory, hypernyms, hyponyms, instance_hypernyms, instance_hyponyms, member_holonyms, part_holonyms, substance_holonyms, member_meronyms, part_meronyms, substance_meronyms, root_hypernyms, lemma_names, antonyms, domains)
    if (exclusions == None):
        return []
    temp = generate_cxx_header_file(index, namespaces, synsets, synset, names, name, os.path.join(directory, "include", "wn", "gen", name+".hpp"), directory, hypernyms, hyponyms, instance_hypernyms, instance_hyponyms, member_holonyms, part_holonyms, substance_holonyms, member_meronyms, part_meronyms, substance_meronyms, root_hypernyms, lemma_names, antonyms, domains)
    if (temp == None):
        return exclusions
    for i in range(len(temp)):
        if not (temp[i] in exclusions):
            exclusions.append(temp[i])
    return exclusions

try:
    synsets = wn.all_synsets()
except:
    nltk.download("wordnet")
limit = 0
index = 0
synsets = wn.all_synsets()
if (sys.flags.debug):
    synsets = list(synsets)
lines = []
headers = []
lines.append("#ifndef SYNSETS_HPP")
lines.append("#define SYNSETS_HPP")
lines.append("#include \"wn/Synset.hpp\"")
lines.append("namespace wn {")
lines.append("\tclass Synsets {")
lines.append("\t\tpublic:")
lines.append("\t\t\ttemplate <typename T> static T* synset() {")
lines.append("\t\t\t\tstatic T singleton;")
lines.append("\t\t\t\treturn &singleton;")
lines.append("\t\t\t}")
lines.append("\t};")
lines.append("}")
namespaces = []
namespaces.append("wn")
#"""
for namespace in namespaces:
    headers.append("namespace %s {"%tuple([namespace]))
#"""
path = os.path.join(os.getcwd(), "wn-domains-3.2-20070223")
domains = {}
if (os.path.exists(path)):
    try:
        descriptor = open(path, "r")
        content = descriptor.readlines()
        descriptor.close()
        for i in range(content):
            code, domain = content[i].strip().split("\t")
            domains[code] = domain.split()
    except:
        pass
names = []
if (limit > 0):
    for synset in synsets:
        name = mangle_synset_name(synset.name())
        names.append(name)
        if (len(names) > limit):
            break
if not (sys.flags.debug):
    synsets = wn.all_synsets()
exclusions = []
for synset in synsets:
    index += 1
    if ((limit > 0) and (index > limit)):
        break
    if (sys.flags.debug):
        print(str(index)+" / "+str(len(synsets)))
    name = mangle_synset_name(synset.name())
    lemma_names = []
    antonyms = []
    lemmas = synset.lemmas()
    for lemma in lemmas:
        lemma_names.append(str(lemma.name()))
        antonym = list(lemma.antonyms())
        for i in range(len(antonym)):
            a = list(wn.synsets(antonym[i].name()))
            for j in range(len(a)):
                if not (a[j] in antonyms):
                    antonyms.append(a[j])
    domain = []
    code = str(synset.offset).zfill(8)+"-"+synset.pos()
    if (code in domains):
        domain = domains[code]
    temp = generate_cxx_class(index, namespaces, synsets, synset, names, name, os.getcwd(), lemma_names, antonyms, domain)
    for i in range(len(temp)):
        if not (temp[i] in exclusions):
            exclusions.append(temp[i])
    #headers.append("#include \"wn/gen/%s.hpp\""%tuple([name]))
    #headers.append("\tclass %s;"%tuple([name]))
if (sys.flags.debug):
    print(json.dumps(exclusions))
    print(str(len(exclusions)))
    print(str(index))
    print(str(len(names)))
    print(str(len(synsets)))
for exlusion in exclusions:
    header = "\tclass %s : public Synset {};"%tuple([exlusion])
    """
    if (header in headers):
        continue
    """
    headers.append(header)
#"""
for namespace in namespaces:
    headers.append("}")
#"""
write_cxx_file(lines+headers+["#endif"], os.path.join(os.getcwd(), "include", "wn", "Synsets.hpp"))

