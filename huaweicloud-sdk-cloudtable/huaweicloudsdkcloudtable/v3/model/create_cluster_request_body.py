# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateClusterRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_name': 'str',
        'datastore': 'Datastore',
        'availability_zone': 'str',
        'nics': 'list[Nics]',
        'cluster_info': 'ClusterInfoBody',
        'enterprise_project_id': 'str',
        'vpc_id': 'str',
        'dbuserpwd': 'str',
        'tags': 'list[ResourceTag]'
    }

    attribute_map = {
        'cluster_name': 'cluster_name',
        'datastore': 'datastore',
        'availability_zone': 'availability_zone',
        'nics': 'nics',
        'cluster_info': 'cluster_info',
        'enterprise_project_id': 'enterprise_project_id',
        'vpc_id': 'vpc_id',
        'dbuserpwd': 'dbuserpwd',
        'tags': 'tags'
    }

    def __init__(self, cluster_name=None, datastore=None, availability_zone=None, nics=None, cluster_info=None, enterprise_project_id=None, vpc_id=None, dbuserpwd=None, tags=None):
        r"""CreateClusterRequestBody

        The model defined in huaweicloud sdk

        :param cluster_name: **参数解释**：集群名称。 **约束限制**：必选，不允许空白；创建后不可修改；名称会用作主机名，因此不允许包含下划线。 **取值范围**：长度 4-64 个字符，以字母开头，只允许字母、数字和连字符。 **默认取值**：不涉及。
        :type cluster_name: str
        :param datastore: 
        :type datastore: :class:`huaweicloudsdkcloudtable.v3.Datastore`
        :param availability_zone: **参数解释**：集群所在可用区，多可用区部署时用逗号分隔多个可用区编码。 **约束限制**：必选，不允许空白；取值必须是当前 region 下已纳管的可用区。 本接口不支持指定节点级可用区，多可用区部署时节点落位由控制台编排，开放 API 侧按控制台使用的可用区编码传入。 **取值范围**：单个可用区编码，或多个以逗号分隔的可用区编码；编码以字母开头，只含字母、数字、点、下划线和连字符。 **默认取值**：不涉及。
        :type availability_zone: str
        :param nics: 网络信息列表。
        :type nics: list[:class:`huaweicloudsdkcloudtable.v3.Nics`]
        :param cluster_info: 
        :type cluster_info: :class:`huaweicloudsdkcloudtable.v3.ClusterInfoBody`
        :param enterprise_project_id: **参数解释**：企业项目ID。 **约束限制**：可选。个人账号无企业项目时无需传入；取值须为已存在的企业项目ID。 **取值范围**：长度 0-255，匹配 ^[a-zA-Z0-9_-]{0,255}$；取 0 表示 default 企业项目。 **默认取值**：0，即 default 企业项目。
        :type enterprise_project_id: str
        :param vpc_id: **参数解释**：虚拟私有云ID。 **约束限制**：必选，不允许空白；须为 UUID 且在当前账号下真实存在，否则返回 VPC 不存在。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。
        :type vpc_id: str
        :param dbuserpwd: **参数解释**：数据库管理员账号 admin 的初始密码，由调用方在创建集群时设置。 **约束限制**：doris、starrocks、clickhouse 必选，必须同时包含大写字母、小写字母、数字， 以及 $ @ ! % * ? &amp; . _ { } ( ) + &#x3D; ^ &lt; &gt; 中的至少一个特殊字符； hbase 引擎无需传入。 **取值范围**：长度 8-16 个字符。 **默认取值**：不涉及。
        :type dbuserpwd: str
        :param tags: 标签列表。创建集群时最多 20 个，创建接口会校验数量、键是否重复以及键值的长度与字符集。 键名不能以 _sys_ 开头。
        :type tags: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        """
        
        

        self._cluster_name = None
        self._datastore = None
        self._availability_zone = None
        self._nics = None
        self._cluster_info = None
        self._enterprise_project_id = None
        self._vpc_id = None
        self._dbuserpwd = None
        self._tags = None
        self.discriminator = None

        self.cluster_name = cluster_name
        self.datastore = datastore
        self.availability_zone = availability_zone
        self.nics = nics
        self.cluster_info = cluster_info
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        self.vpc_id = vpc_id
        if dbuserpwd is not None:
            self.dbuserpwd = dbuserpwd
        if tags is not None:
            self.tags = tags

    @property
    def cluster_name(self):
        r"""Gets the cluster_name of this CreateClusterRequestBody.

        **参数解释**：集群名称。 **约束限制**：必选，不允许空白；创建后不可修改；名称会用作主机名，因此不允许包含下划线。 **取值范围**：长度 4-64 个字符，以字母开头，只允许字母、数字和连字符。 **默认取值**：不涉及。

        :return: The cluster_name of this CreateClusterRequestBody.
        :rtype: str
        """
        return self._cluster_name

    @cluster_name.setter
    def cluster_name(self, cluster_name):
        r"""Sets the cluster_name of this CreateClusterRequestBody.

        **参数解释**：集群名称。 **约束限制**：必选，不允许空白；创建后不可修改；名称会用作主机名，因此不允许包含下划线。 **取值范围**：长度 4-64 个字符，以字母开头，只允许字母、数字和连字符。 **默认取值**：不涉及。

        :param cluster_name: The cluster_name of this CreateClusterRequestBody.
        :type cluster_name: str
        """
        self._cluster_name = cluster_name

    @property
    def datastore(self):
        r"""Gets the datastore of this CreateClusterRequestBody.

        :return: The datastore of this CreateClusterRequestBody.
        :rtype: :class:`huaweicloudsdkcloudtable.v3.Datastore`
        """
        return self._datastore

    @datastore.setter
    def datastore(self, datastore):
        r"""Sets the datastore of this CreateClusterRequestBody.

        :param datastore: The datastore of this CreateClusterRequestBody.
        :type datastore: :class:`huaweicloudsdkcloudtable.v3.Datastore`
        """
        self._datastore = datastore

    @property
    def availability_zone(self):
        r"""Gets the availability_zone of this CreateClusterRequestBody.

        **参数解释**：集群所在可用区，多可用区部署时用逗号分隔多个可用区编码。 **约束限制**：必选，不允许空白；取值必须是当前 region 下已纳管的可用区。 本接口不支持指定节点级可用区，多可用区部署时节点落位由控制台编排，开放 API 侧按控制台使用的可用区编码传入。 **取值范围**：单个可用区编码，或多个以逗号分隔的可用区编码；编码以字母开头，只含字母、数字、点、下划线和连字符。 **默认取值**：不涉及。

        :return: The availability_zone of this CreateClusterRequestBody.
        :rtype: str
        """
        return self._availability_zone

    @availability_zone.setter
    def availability_zone(self, availability_zone):
        r"""Sets the availability_zone of this CreateClusterRequestBody.

        **参数解释**：集群所在可用区，多可用区部署时用逗号分隔多个可用区编码。 **约束限制**：必选，不允许空白；取值必须是当前 region 下已纳管的可用区。 本接口不支持指定节点级可用区，多可用区部署时节点落位由控制台编排，开放 API 侧按控制台使用的可用区编码传入。 **取值范围**：单个可用区编码，或多个以逗号分隔的可用区编码；编码以字母开头，只含字母、数字、点、下划线和连字符。 **默认取值**：不涉及。

        :param availability_zone: The availability_zone of this CreateClusterRequestBody.
        :type availability_zone: str
        """
        self._availability_zone = availability_zone

    @property
    def nics(self):
        r"""Gets the nics of this CreateClusterRequestBody.

        网络信息列表。

        :return: The nics of this CreateClusterRequestBody.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.Nics`]
        """
        return self._nics

    @nics.setter
    def nics(self, nics):
        r"""Sets the nics of this CreateClusterRequestBody.

        网络信息列表。

        :param nics: The nics of this CreateClusterRequestBody.
        :type nics: list[:class:`huaweicloudsdkcloudtable.v3.Nics`]
        """
        self._nics = nics

    @property
    def cluster_info(self):
        r"""Gets the cluster_info of this CreateClusterRequestBody.

        :return: The cluster_info of this CreateClusterRequestBody.
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ClusterInfoBody`
        """
        return self._cluster_info

    @cluster_info.setter
    def cluster_info(self, cluster_info):
        r"""Sets the cluster_info of this CreateClusterRequestBody.

        :param cluster_info: The cluster_info of this CreateClusterRequestBody.
        :type cluster_info: :class:`huaweicloudsdkcloudtable.v3.ClusterInfoBody`
        """
        self._cluster_info = cluster_info

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this CreateClusterRequestBody.

        **参数解释**：企业项目ID。 **约束限制**：可选。个人账号无企业项目时无需传入；取值须为已存在的企业项目ID。 **取值范围**：长度 0-255，匹配 ^[a-zA-Z0-9_-]{0,255}$；取 0 表示 default 企业项目。 **默认取值**：0，即 default 企业项目。

        :return: The enterprise_project_id of this CreateClusterRequestBody.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this CreateClusterRequestBody.

        **参数解释**：企业项目ID。 **约束限制**：可选。个人账号无企业项目时无需传入；取值须为已存在的企业项目ID。 **取值范围**：长度 0-255，匹配 ^[a-zA-Z0-9_-]{0,255}$；取 0 表示 default 企业项目。 **默认取值**：0，即 default 企业项目。

        :param enterprise_project_id: The enterprise_project_id of this CreateClusterRequestBody.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def vpc_id(self):
        r"""Gets the vpc_id of this CreateClusterRequestBody.

        **参数解释**：虚拟私有云ID。 **约束限制**：必选，不允许空白；须为 UUID 且在当前账号下真实存在，否则返回 VPC 不存在。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。

        :return: The vpc_id of this CreateClusterRequestBody.
        :rtype: str
        """
        return self._vpc_id

    @vpc_id.setter
    def vpc_id(self, vpc_id):
        r"""Sets the vpc_id of this CreateClusterRequestBody.

        **参数解释**：虚拟私有云ID。 **约束限制**：必选，不允许空白；须为 UUID 且在当前账号下真实存在，否则返回 VPC 不存在。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。

        :param vpc_id: The vpc_id of this CreateClusterRequestBody.
        :type vpc_id: str
        """
        self._vpc_id = vpc_id

    @property
    def dbuserpwd(self):
        r"""Gets the dbuserpwd of this CreateClusterRequestBody.

        **参数解释**：数据库管理员账号 admin 的初始密码，由调用方在创建集群时设置。 **约束限制**：doris、starrocks、clickhouse 必选，必须同时包含大写字母、小写字母、数字， 以及 $ @ ! % * ? & . _ { } ( ) + = ^ < > 中的至少一个特殊字符； hbase 引擎无需传入。 **取值范围**：长度 8-16 个字符。 **默认取值**：不涉及。

        :return: The dbuserpwd of this CreateClusterRequestBody.
        :rtype: str
        """
        return self._dbuserpwd

    @dbuserpwd.setter
    def dbuserpwd(self, dbuserpwd):
        r"""Sets the dbuserpwd of this CreateClusterRequestBody.

        **参数解释**：数据库管理员账号 admin 的初始密码，由调用方在创建集群时设置。 **约束限制**：doris、starrocks、clickhouse 必选，必须同时包含大写字母、小写字母、数字， 以及 $ @ ! % * ? & . _ { } ( ) + = ^ < > 中的至少一个特殊字符； hbase 引擎无需传入。 **取值范围**：长度 8-16 个字符。 **默认取值**：不涉及。

        :param dbuserpwd: The dbuserpwd of this CreateClusterRequestBody.
        :type dbuserpwd: str
        """
        self._dbuserpwd = dbuserpwd

    @property
    def tags(self):
        r"""Gets the tags of this CreateClusterRequestBody.

        标签列表。创建集群时最多 20 个，创建接口会校验数量、键是否重复以及键值的长度与字符集。 键名不能以 _sys_ 开头。

        :return: The tags of this CreateClusterRequestBody.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateClusterRequestBody.

        标签列表。创建集群时最多 20 个，创建接口会校验数量、键是否重复以及键值的长度与字符集。 键名不能以 _sys_ 开头。

        :param tags: The tags of this CreateClusterRequestBody.
        :type tags: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        """
        self._tags = tags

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
        if not isinstance(other, CreateClusterRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
