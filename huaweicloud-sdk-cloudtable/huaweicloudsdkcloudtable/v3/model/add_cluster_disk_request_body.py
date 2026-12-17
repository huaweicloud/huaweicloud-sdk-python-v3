# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AddClusterDiskRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_type': 'str',
        'disk_num': 'int'
    }

    attribute_map = {
        'instance_type': 'instance_type',
        'disk_num': 'disk_num'
    }

    def __init__(self, instance_type=None, disk_num=None):
        r"""AddClusterDiskRequestBody

        The model defined in huaweicloud sdk

        :param instance_type: **参数解释**：增加磁盘的节点类型。 **约束限制**：必填；当前仅 StarRocks 集群支持增加磁盘，只能指定 backend。 **取值范围**：backend。 **默认取值**：不涉及。
        :type instance_type: str
        :param disk_num: **参数解释**：增加后的磁盘总数。 **约束限制**：必填，必须大于当前磁盘数；单节点磁盘总数不超过 10 块，且新增磁盘数量不能超过账号云硬盘配额的可用量。 **取值范围**：1-10，实际取值受当前磁盘数与云硬盘配额约束。 **默认取值**：不涉及。
        :type disk_num: int
        """
        
        

        self._instance_type = None
        self._disk_num = None
        self.discriminator = None

        self.instance_type = instance_type
        self.disk_num = disk_num

    @property
    def instance_type(self):
        r"""Gets the instance_type of this AddClusterDiskRequestBody.

        **参数解释**：增加磁盘的节点类型。 **约束限制**：必填；当前仅 StarRocks 集群支持增加磁盘，只能指定 backend。 **取值范围**：backend。 **默认取值**：不涉及。

        :return: The instance_type of this AddClusterDiskRequestBody.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this AddClusterDiskRequestBody.

        **参数解释**：增加磁盘的节点类型。 **约束限制**：必填；当前仅 StarRocks 集群支持增加磁盘，只能指定 backend。 **取值范围**：backend。 **默认取值**：不涉及。

        :param instance_type: The instance_type of this AddClusterDiskRequestBody.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def disk_num(self):
        r"""Gets the disk_num of this AddClusterDiskRequestBody.

        **参数解释**：增加后的磁盘总数。 **约束限制**：必填，必须大于当前磁盘数；单节点磁盘总数不超过 10 块，且新增磁盘数量不能超过账号云硬盘配额的可用量。 **取值范围**：1-10，实际取值受当前磁盘数与云硬盘配额约束。 **默认取值**：不涉及。

        :return: The disk_num of this AddClusterDiskRequestBody.
        :rtype: int
        """
        return self._disk_num

    @disk_num.setter
    def disk_num(self, disk_num):
        r"""Sets the disk_num of this AddClusterDiskRequestBody.

        **参数解释**：增加后的磁盘总数。 **约束限制**：必填，必须大于当前磁盘数；单节点磁盘总数不超过 10 块，且新增磁盘数量不能超过账号云硬盘配额的可用量。 **取值范围**：1-10，实际取值受当前磁盘数与云硬盘配额约束。 **默认取值**：不涉及。

        :param disk_num: The disk_num of this AddClusterDiskRequestBody.
        :type disk_num: int
        """
        self._disk_num = disk_num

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
        if not isinstance(other, AddClusterDiskRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
