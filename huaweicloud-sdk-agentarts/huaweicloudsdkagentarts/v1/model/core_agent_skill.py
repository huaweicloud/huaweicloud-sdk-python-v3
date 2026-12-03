# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentSkill:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'skill_id': 'str',
        'skill_name': 'str',
        'description': 'str',
        'version': 'int'
    }

    attribute_map = {
        'skill_id': 'skill_id',
        'skill_name': 'skill_name',
        'description': 'description',
        'version': 'version'
    }

    def __init__(self, skill_id=None, skill_name=None, description=None, version=None):
        r"""CoreAgentSkill

        The model defined in huaweicloud sdk

        :param skill_id: **参数解释**： 引用已创建的Skill资源的唯一标识ID。来源于我的资产。 **约束限制**： Skill资源需提前创建。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type skill_id: str
        :param skill_name: **参数解释**： 引用已创建的Skill资源名称。来源于我的资产。 **约束限制**： Skill资源需提前创建。 **取值范围**： 长度为1-128个字符。 **默认取值**： 不涉及。
        :type skill_name: str
        :param description: **参数解释**： 技能在当前智能体中的用途说明，便于理解该技能在此智能体场景下的作用。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。
        :type description: str
        :param version: **参数解释**： 引用的Skill资源版本号。 **约束限制**： 未指定时使用Skill资源的最新版本。 **取值范围**： 1-10000。 **默认取值**： 不涉及。
        :type version: int
        """
        
        

        self._skill_id = None
        self._skill_name = None
        self._description = None
        self._version = None
        self.discriminator = None

        self.skill_id = skill_id
        self.skill_name = skill_name
        if description is not None:
            self.description = description
        if version is not None:
            self.version = version

    @property
    def skill_id(self):
        r"""Gets the skill_id of this CoreAgentSkill.

        **参数解释**： 引用已创建的Skill资源的唯一标识ID。来源于我的资产。 **约束限制**： Skill资源需提前创建。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The skill_id of this CoreAgentSkill.
        :rtype: str
        """
        return self._skill_id

    @skill_id.setter
    def skill_id(self, skill_id):
        r"""Sets the skill_id of this CoreAgentSkill.

        **参数解释**： 引用已创建的Skill资源的唯一标识ID。来源于我的资产。 **约束限制**： Skill资源需提前创建。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param skill_id: The skill_id of this CoreAgentSkill.
        :type skill_id: str
        """
        self._skill_id = skill_id

    @property
    def skill_name(self):
        r"""Gets the skill_name of this CoreAgentSkill.

        **参数解释**： 引用已创建的Skill资源名称。来源于我的资产。 **约束限制**： Skill资源需提前创建。 **取值范围**： 长度为1-128个字符。 **默认取值**： 不涉及。

        :return: The skill_name of this CoreAgentSkill.
        :rtype: str
        """
        return self._skill_name

    @skill_name.setter
    def skill_name(self, skill_name):
        r"""Sets the skill_name of this CoreAgentSkill.

        **参数解释**： 引用已创建的Skill资源名称。来源于我的资产。 **约束限制**： Skill资源需提前创建。 **取值范围**： 长度为1-128个字符。 **默认取值**： 不涉及。

        :param skill_name: The skill_name of this CoreAgentSkill.
        :type skill_name: str
        """
        self._skill_name = skill_name

    @property
    def description(self):
        r"""Gets the description of this CoreAgentSkill.

        **参数解释**： 技能在当前智能体中的用途说明，便于理解该技能在此智能体场景下的作用。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :return: The description of this CoreAgentSkill.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CoreAgentSkill.

        **参数解释**： 技能在当前智能体中的用途说明，便于理解该技能在此智能体场景下的作用。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :param description: The description of this CoreAgentSkill.
        :type description: str
        """
        self._description = description

    @property
    def version(self):
        r"""Gets the version of this CoreAgentSkill.

        **参数解释**： 引用的Skill资源版本号。 **约束限制**： 未指定时使用Skill资源的最新版本。 **取值范围**： 1-10000。 **默认取值**： 不涉及。

        :return: The version of this CoreAgentSkill.
        :rtype: int
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this CoreAgentSkill.

        **参数解释**： 引用的Skill资源版本号。 **约束限制**： 未指定时使用Skill资源的最新版本。 **取值范围**： 1-10000。 **默认取值**： 不涉及。

        :param version: The version of this CoreAgentSkill.
        :type version: int
        """
        self._version = version

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, CoreAgentSkill):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
