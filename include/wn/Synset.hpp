#ifndef SYNSET_HPP
#define SYNSET_HPP

#include <string>

namespace wn {
    class Synset {
        public:
            Synset(const std::string& partOfSpeech);
            virtual ~Synset();
            virtual const Synset** hypernyms(void) const;
            virtual const Synset** hyponyms(void) const;
            virtual const Synset** member_holonyms(void) const;
            virtual const Synset** root_hypernyms(void) const;
            virtual const char** lemma_names(void) const;
            const std::string& pos() const;
        private:
            std::string partOfSpeech;
    };
}

#endif

