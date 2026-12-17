# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SfsTurboConnectionItem:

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
        'sfs_id': 'str'
    }

    attribute_map = {
        'name': 'name',
        'sfs_id': 'sfsId'
    }

    def __init__(self, name=None, sfs_id=None):
        r"""SfsTurboConnectionItem

        The model defined in huaweicloud sdk

        :param name: **参数解释**：sfsTurbo实例的名称。 **取值范围**：不涉及。
        :type name: str
        :param sfs_id: **参数解释**：sfsTurbo实例的ID。 **取值范围**：不涉及。
        :type sfs_id: str
        """
        
        

        self._name = None
        self._sfs_id = None
        self.discriminator = None

        self.name = name
        self.sfs_id = sfs_id

    @property
    def name(self):
        r"""Gets the name of this SfsTurboConnectionItem.

        **参数解释**：sfsTurbo实例的名称。 **取值范围**：不涉及。

        :return: The name of this SfsTurboConnectionItem.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this SfsTurboConnectionItem.

        **参数解释**：sfsTurbo实例的名称。 **取值范围**：不涉及。

        :param name: The name of this SfsTurboConnectionItem.
        :type name: str
        """
        self._name = name

    @property
    def sfs_id(self):
        r"""Gets the sfs_id of this SfsTurboConnectionItem.

        **参数解释**：sfsTurbo实例的ID。 **取值范围**：不涉及。

        :return: The sfs_id of this SfsTurboConnectionItem.
        :rtype: str
        """
        return self._sfs_id

    @sfs_id.setter
    def sfs_id(self, sfs_id):
        r"""Sets the sfs_id of this SfsTurboConnectionItem.

        **参数解释**：sfsTurbo实例的ID。 **取值范围**：不涉及。

        :param sfs_id: The sfs_id of this SfsTurboConnectionItem.
        :type sfs_id: str
        """
        self._sfs_id = sfs_id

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
        if not isinstance(other, SfsTurboConnectionItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
