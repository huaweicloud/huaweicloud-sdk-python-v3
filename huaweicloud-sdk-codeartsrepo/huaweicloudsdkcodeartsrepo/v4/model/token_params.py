# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class TokenParams:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'duration': 'int',
        'scopes': 'list[str]',
        'description': 'str'
    }

    attribute_map = {
        'name': 'name',
        'duration': 'duration',
        'scopes': 'scopes',
        'description': 'description'
    }

    def __init__(self, name=None, duration=None, scopes=None, description=None):
        r"""TokenParams

        The model defined in huaweicloud sdk

        :param name: **参数解释：** 令牌名称。 **取值范围：** 字符串长度不少于1，不超过1000。
        :type name: str
        :param duration: **参数解释：** 令牌有效时长，单位为秒，会从当前时间开始计算。 **取值范围：** [900s, 86400s]，如果不传时默认86400。
        :type duration: int
        :param scopes: **参数解释：** 令牌权限点。 **取值范围：** [download, push]。不传该参数时会默认同时赋值download、push，且该参数当前只支持同时传download、push。
        :type scopes: list[str]
        :param description: **参数解释：** 令牌的描述。 **取值范围：** 字符串长度不少于1，不超过1000。
        :type description: str
        """
        
        

        self._name = None
        self._duration = None
        self._scopes = None
        self._description = None
        self.discriminator = None

        self.name = name
        if duration is not None:
            self.duration = duration
        if scopes is not None:
            self.scopes = scopes
        if description is not None:
            self.description = description

    @property
    def name(self):
        r"""Gets the name of this TokenParams.

        **参数解释：** 令牌名称。 **取值范围：** 字符串长度不少于1，不超过1000。

        :return: The name of this TokenParams.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this TokenParams.

        **参数解释：** 令牌名称。 **取值范围：** 字符串长度不少于1，不超过1000。

        :param name: The name of this TokenParams.
        :type name: str
        """
        self._name = name

    @property
    def duration(self):
        r"""Gets the duration of this TokenParams.

        **参数解释：** 令牌有效时长，单位为秒，会从当前时间开始计算。 **取值范围：** [900s, 86400s]，如果不传时默认86400。

        :return: The duration of this TokenParams.
        :rtype: int
        """
        return self._duration

    @duration.setter
    def duration(self, duration):
        r"""Sets the duration of this TokenParams.

        **参数解释：** 令牌有效时长，单位为秒，会从当前时间开始计算。 **取值范围：** [900s, 86400s]，如果不传时默认86400。

        :param duration: The duration of this TokenParams.
        :type duration: int
        """
        self._duration = duration

    @property
    def scopes(self):
        r"""Gets the scopes of this TokenParams.

        **参数解释：** 令牌权限点。 **取值范围：** [download, push]。不传该参数时会默认同时赋值download、push，且该参数当前只支持同时传download、push。

        :return: The scopes of this TokenParams.
        :rtype: list[str]
        """
        return self._scopes

    @scopes.setter
    def scopes(self, scopes):
        r"""Sets the scopes of this TokenParams.

        **参数解释：** 令牌权限点。 **取值范围：** [download, push]。不传该参数时会默认同时赋值download、push，且该参数当前只支持同时传download、push。

        :param scopes: The scopes of this TokenParams.
        :type scopes: list[str]
        """
        self._scopes = scopes

    @property
    def description(self):
        r"""Gets the description of this TokenParams.

        **参数解释：** 令牌的描述。 **取值范围：** 字符串长度不少于1，不超过1000。

        :return: The description of this TokenParams.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this TokenParams.

        **参数解释：** 令牌的描述。 **取值范围：** 字符串长度不少于1，不超过1000。

        :param description: The description of this TokenParams.
        :type description: str
        """
        self._description = description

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
        if not isinstance(other, TokenParams):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
