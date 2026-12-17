# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BackupObject:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'object_type': 'str',
        'object_name': 'str'
    }

    attribute_map = {
        'object_type': 'object_type',
        'object_name': 'object_name'
    }

    def __init__(self, object_type=None, object_name=None):
        r"""BackupObject

        The model defined in huaweicloud sdk

        :param object_type: **参数解释**：备份对象类型。 **约束限制**：必选。当前只支持表级备份对象，固定取 TABLE。 **取值范围**：TABLE。 **默认取值**：不涉及。
        :type object_type: str
        :param object_name: **参数解释**：备份对象名称，即表名。 **约束限制**：必选，须为集群中实际存在的表名。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。
        :type object_name: str
        """
        
        

        self._object_type = None
        self._object_name = None
        self.discriminator = None

        self.object_type = object_type
        self.object_name = object_name

    @property
    def object_type(self):
        r"""Gets the object_type of this BackupObject.

        **参数解释**：备份对象类型。 **约束限制**：必选。当前只支持表级备份对象，固定取 TABLE。 **取值范围**：TABLE。 **默认取值**：不涉及。

        :return: The object_type of this BackupObject.
        :rtype: str
        """
        return self._object_type

    @object_type.setter
    def object_type(self, object_type):
        r"""Sets the object_type of this BackupObject.

        **参数解释**：备份对象类型。 **约束限制**：必选。当前只支持表级备份对象，固定取 TABLE。 **取值范围**：TABLE。 **默认取值**：不涉及。

        :param object_type: The object_type of this BackupObject.
        :type object_type: str
        """
        self._object_type = object_type

    @property
    def object_name(self):
        r"""Gets the object_name of this BackupObject.

        **参数解释**：备份对象名称，即表名。 **约束限制**：必选，须为集群中实际存在的表名。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。

        :return: The object_name of this BackupObject.
        :rtype: str
        """
        return self._object_name

    @object_name.setter
    def object_name(self, object_name):
        r"""Sets the object_name of this BackupObject.

        **参数解释**：备份对象名称，即表名。 **约束限制**：必选，须为集群中实际存在的表名。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。

        :param object_name: The object_name of this BackupObject.
        :type object_name: str
        """
        self._object_name = object_name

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
        if not isinstance(other, BackupObject):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
