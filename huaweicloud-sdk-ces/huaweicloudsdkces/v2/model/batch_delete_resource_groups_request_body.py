# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchDeleteResourceGroupsRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'group_ids': 'list[str]'
    }

    attribute_map = {
        'group_ids': 'group_ids'
    }

    def __init__(self, group_ids=None):
        r"""BatchDeleteResourceGroupsRequestBody

        The model defined in huaweicloud sdk

        :param group_ids: **参数解释**： 需要批量删除的资源分组ID列表。 **约束限制**： 列表长度为1到100。 
        :type group_ids: list[str]
        """
        
        

        self._group_ids = None
        self.discriminator = None

        self.group_ids = group_ids

    @property
    def group_ids(self):
        r"""Gets the group_ids of this BatchDeleteResourceGroupsRequestBody.

        **参数解释**： 需要批量删除的资源分组ID列表。 **约束限制**： 列表长度为1到100。 

        :return: The group_ids of this BatchDeleteResourceGroupsRequestBody.
        :rtype: list[str]
        """
        return self._group_ids

    @group_ids.setter
    def group_ids(self, group_ids):
        r"""Sets the group_ids of this BatchDeleteResourceGroupsRequestBody.

        **参数解释**： 需要批量删除的资源分组ID列表。 **约束限制**： 列表长度为1到100。 

        :param group_ids: The group_ids of this BatchDeleteResourceGroupsRequestBody.
        :type group_ids: list[str]
        """
        self._group_ids = group_ids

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
        if not isinstance(other, BatchDeleteResourceGroupsRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
