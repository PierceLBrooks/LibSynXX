#ifndef SYNSET_HPP
#define SYNSET_HPP

#include <string>

namespace wn {
    class Synset {
        public:
            Synset();
            Synset(const std::string& identifier, const std::string& partOfSpeech);
            virtual ~Synset();
            virtual const Synset** antonyms(void) const;
            virtual const Synset** hypernyms(void) const;
            virtual const Synset** hyponyms(void) const;
            virtual const Synset** instance_hypernyms(void) const;
            virtual const Synset** instance_hyponyms(void) const;
            virtual const Synset** member_holonyms(void) const;
            virtual const Synset** part_holonyms(void) const;
            virtual const Synset** substance_holonyms(void) const;
            virtual const Synset** member_meronyms(void) const;
            virtual const Synset** part_meronyms(void) const;
            virtual const Synset** substance_meronyms(void) const;
            virtual const Synset** root_hypernyms(void) const;
            virtual const char** lemma_names(void) const;
            virtual const char** domains(void) const;
            const std::string& identity() const;
            const std::string& pos() const;
        private:
            std::string identifier;
            std::string partOfSpeech;
    };
}

#endif

