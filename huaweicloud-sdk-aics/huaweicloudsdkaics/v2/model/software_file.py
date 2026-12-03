# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SoftwareFile:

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
        'type': 'str'
    }

    attribute_map = {
        'name': 'name',
        'type': 'type'
    }

    def __init__(self, name=None, type=None):
        r"""SoftwareFile

        The model defined in huaweicloud sdk

        :param name: **参数解释**: 软件中的文件名。 **取值范围**: 只能由英文字母、数字及“_”、“-”、“.”组成，且长度为1-128。 
        :type name: str
        :param type: **参数解释**: 软件中的文件类型，如HDK包括的类型有driver/firmware/mcu。 **取值范围**: 只能由英文字母、数字及“_”、“-”、“.”组成，且长度为1-64。 
        :type type: str
        """
        
        

        self._name = None
        self._type = None
        self.discriminator = None

        self.name = name
        self.type = type

    @property
    def name(self):
        r"""Gets the name of this SoftwareFile.

        **参数解释**: 软件中的文件名。 **取值范围**: 只能由英文字母、数字及“_”、“-”、“.”组成，且长度为1-128。 

        :return: The name of this SoftwareFile.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this SoftwareFile.

        **参数解释**: 软件中的文件名。 **取值范围**: 只能由英文字母、数字及“_”、“-”、“.”组成，且长度为1-128。 

        :param name: The name of this SoftwareFile.
        :type name: str
        """
        self._name = name

    @property
    def type(self):
        r"""Gets the type of this SoftwareFile.

        **参数解释**: 软件中的文件类型，如HDK包括的类型有driver/firmware/mcu。 **取值范围**: 只能由英文字母、数字及“_”、“-”、“.”组成，且长度为1-64。 

        :return: The type of this SoftwareFile.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this SoftwareFile.

        **参数解释**: 软件中的文件类型，如HDK包括的类型有driver/firmware/mcu。 **取值范围**: 只能由英文字母、数字及“_”、“-”、“.”组成，且长度为1-64。 

        :param type: The type of this SoftwareFile.
        :type type: str
        """
        self._type = type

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
        if not isinstance(other, SoftwareFile):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
